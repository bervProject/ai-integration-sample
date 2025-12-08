'use strict';

const Hapi = require('@hapi/hapi');
const { sendAi } = require('./sendAi');

const init = async () => {

    const server = Hapi.server({
        port: 5000,
        host: 'localhost',
        "routes": {
            "cors": true
        }
    });

    server.route({
        path: '/predict',
        method: 'POST',
        options: {
            payload: {
                output: 'data',
                parse: true,
                allow: 'multipart/form-data',
                multipart: true
            },
            handler: async (request, h) => {
                const data = request.payload;
                if (data.file) { // Assuming 'file' is the name of your file input
                    const fileStream = data.file;
                    return await sendAi(fileStream);
                }
                return 'No file uploaded.';
            }
        }
    });

    await server.start();
    console.log('Server running on %s', server.info.uri);
};

process.on('unhandledRejection', (err) => {

    console.log(err);
    process.exit(1);
});

init();