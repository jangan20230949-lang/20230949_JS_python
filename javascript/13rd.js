var check = document.querySelector("#shippingInfo");

// 체크박스를 클릭했을 때 실행
check.addEventListener("click", function() {
    if (check.checked == true) {
        // 체크되었다면 주문 정보를 배송 정보에 복사
        document.querySelector("#shippingName").value = document.querySelector("#billingName").value;
        document.querySelector("#shippingTel").value = document.querySelector("#billingTel").value;
        document.querySelector("#shippingAddr").value = document.querySelector("#billingAddr").value;
    }
    else {
        // 체크되지 않았다면 배송 정보를 지움
        document.querySelector("#shippingName").value = "";
        document.querySelector("#shippingTel").value = "";
        document.querySelector("#shippingAddr").value = "";
    }
});