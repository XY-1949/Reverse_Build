import frida
import sys

rdev = frida.get_remote_device()
session = rdev.attach("车智赢+")  # 设置为需要Hook的应用的名称

scr = """
Java.perform(function(){
    //设置包，类
    var SecurityUtil = Java.use("com.autohome.ankit.utils.SecurityUtil");
    //Hook 替换
    SecurityUtil.encodeMD5.implementation = function(str1){
    //执行原来的方法
    console.log("传入的参数为 ：",str1);
    var res = this.encodeMD5(str1);
    console.log("加密后为：",res);
    return res;
})
"""


script = session.create_script(scr)
def on_message(message, data):
    print(message,data)

script.on("message",on_message)
script.load()
sys.stdin.read()
