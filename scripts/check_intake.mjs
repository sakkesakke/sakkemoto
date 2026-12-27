import assert from 'node:assert/strict';
import {buildMessage} from '../assets/intake.mjs';
assert.equal(buildMessage('Hi', ['One?', '  ', ' Two? '], 'Bye'), 'Hi\n\n1. One?\n2. Two?\n\nBye');
assert.equal(buildMessage('Hi', [], 'Bye'), 'Hi\n\nBye');
console.log('PASS: client question builder numbering, blank questions and empty list.');
