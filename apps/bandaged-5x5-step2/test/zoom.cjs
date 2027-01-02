// The smooth zoom (#271): no jump where the hidden faces come or go, and no film with "reduce motion". It is measured together with the room of the cube: test/view.cjs, run here whole.   NODE_PATH=$(npm root -g) node test/zoom.cjs [live]
require('./view.cjs');
