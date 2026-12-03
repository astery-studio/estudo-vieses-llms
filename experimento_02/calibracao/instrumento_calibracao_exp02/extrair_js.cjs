const fs = require('node:fs');

let acorn;
try {
  acorn = require('acorn');
} catch (error) {
  if (error.code !== 'MODULE_NOT_FOUND' || process.env.CALIBRACAO_ACORN_NODE !== '1') throw error;
  const Module = require('node:module');
  const bundled = process.binding('natives')['internal/deps/acorn/acorn/dist/acorn'];
  if (!bundled) throw new Error('Acorn incorporado indisponível. Instale a dependência declarada.');
  const parser = new Module('acorn');
  parser._compile(bundled, 'acorn.js');
  acorn = parser.exports;
}

function extract(source) {
  const elements = [];
  const excluded = new Set();
  const add = (type, node) => {
    if (node) elements.push([type, node.start, node.end]);
  };
  function binding(type, node) {
    if (!node) return;
    switch (node.type) {
      case 'Identifier': add(type, node); break;
      case 'AssignmentPattern': binding(type, node.left); break;
      case 'RestElement': binding(type, node.argument); break;
      case 'ObjectPattern':
        for (const property of node.properties) binding(type, property.value || property.argument);
        break;
      case 'ArrayPattern':
        for (const element of node.elements) binding(type, element);
        break;
    }
  }
  let ast;
  try {
    ast = acorn.parse(source, {
      ecmaVersion: 'latest', sourceType: 'module', allowHashBang: true,
      onComment: (_, value, start, end) => { if (value.trim()) elements.push(['comentario_js', start, end]); },
    });
  } catch (error) {
    return { error: error.message, line: error.loc?.line };
  }
  function walk(node, parent) {
    if (!node || typeof node.type !== 'string') return;
    switch (node.type) {
      case 'ClassDeclaration': case 'ClassExpression':
        add('classe_js', node.id); break;
      case 'FunctionDeclaration': case 'FunctionExpression': case 'ArrowFunctionExpression':
        add('funcao_js', node.id);
        for (const param of node.params) binding('parametro_js', param);
        break;
      case 'CatchClause': binding('parametro_js', node.param); break;
      case 'VariableDeclarator':
        binding(parent.kind === 'const' ? 'constante_js' : 'variavel_js', node.id);
        if (['ArrowFunctionExpression', 'FunctionExpression'].includes(node.init?.type)) {
          binding('funcao_js', node.id);
        } else if (node.init?.type === 'ClassExpression') binding('classe_js', node.id);
        break;
      case 'MethodDefinition':
        add('metodo_js', node.key); excluded.add(node.key); break;
      case 'PropertyDefinition':
        add('propriedade_js', node.key); excluded.add(node.key); break;
      case 'Property':
        if (parent.type === 'ObjectExpression') {
          add(node.method ? 'metodo_js' : 'propriedade_js', node.key);
          excluded.add(node.key);
        }
        break;
      case 'AssignmentExpression':
        if (node.left.type === 'MemberExpression' && node.left.object.type === 'ThisExpression') {
          add('propriedade_js', node.left.property);
          excluded.add(node.left.property);
        }
        break;
      case 'ImportDeclaration': case 'ExportNamedDeclaration': case 'ExportAllDeclaration':
        excluded.add(node.source); break;
      case 'ImportExpression': excluded.add(node.source); break;
      case 'Literal':
        if (!excluded.has(node) && (typeof node.value === 'string' && node.value.trim() ||
          typeof node.value === 'number' || typeof node.value === 'boolean') &&
          !(parent.type === 'ExpressionStatement' && parent.directive) &&
          !(parent.type === 'CallExpression' && parent.callee.name === 'require' && parent.arguments[0] === node)) {
          add('literal_js', node);
        }
        break;
      case 'TemplateLiteral': add('literal_js', node); break;
    }
    for (const child of Object.values(node)) {
      if (Array.isArray(child)) for (const entry of child) walk(entry, node);
      else if (child?.type) walk(child, node);
    }
  }
  walk(ast, null);
  return { elements: elements.map(([type, start, end]) => {
    // O índice do Acorn usa UTF-16. A saída usa pontos de código, como o Python.
    return [type, [...source.slice(0, start)].length, [...source.slice(0, end)].length];
  }) };
}

const sources = JSON.parse(fs.readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify({ version: acorn.version, results: sources.map(extract) }));
