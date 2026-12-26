const listTabButtons = document.querySelectorAll('#tab-buttons button');
const listTabPanel = document.querySelectorAll('#tab-panel > div');
const closePanel = document.getElementById('close-panel');

const listToolbarMenuHasSubmenu = document.querySelectorAll('#toolbar-menu .has-submenu');
const listToolbarSubmenu = document.querySelectorAll('#toolbar-submenu > div');
const closeSubmenu = document.getElementById('close-submenu');

/* duplicate the colour palette so there are two element references to match with drawing-color and erasing-color */
const listToolbarSubmenuArray = Array.from(listToolbarSubmenu);
for (i = 0; i < listToolbarSubmenuArray.length; i++) {
    if (listToolbarSubmenuArray[i].id === 'color-palette') {
        listToolbarSubmenuArray.splice(i, 0, listToolbarSubmenuArray[i]);
        break; /* break to avoid an infinite loop of revisiting the duplicated element */
    }
};

function manageHiddenPanels(listButtons, listPanels, closeButton) {
    listButtons.forEach(function(button, i) {
        const panel = listPanels[i];
        if (!panel) {return};
        button.addEventListener('click', () => {
            if (button.classList.contains('active')) {
                button.classList.remove('active');
                panel.classList.remove('active');
            } else {
                listButtons.forEach(function(btn) {btn.classList.remove('active');});
                listPanels.forEach(function(pan) {pan.classList.remove('active');});
                button.classList.add('active');
                panel.classList.add('active');
            }
        });
    });

    closeButton.addEventListener('click', () => {
        listButtons.forEach(function(btn) {btn.classList.remove('active');});
        listPanels.forEach(function(pan) {pan.classList.remove('active');});
    });
}

manageHiddenPanels(listTabButtons, listTabPanel, closePanel);
manageHiddenPanels(listToolbarMenuHasSubmenu, listToolbarSubmenuArray, closeSubmenu);