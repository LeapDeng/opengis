# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'E:\Github_Repo\MyRepository\osgeo_book2\code\qgis\ch111\plugins\netcdfextractor\NetcdfExtractor_dialog_base.ui'
#
# Created by: PyQt5 UI code generator 5.11.3
#
# WARNING! All changes made in this file will be lost!

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_NetcdfExtractorDialogBase(object):
    def setupUi(self, NetcdfExtractorDialogBase):
        NetcdfExtractorDialogBase.setObjectName("NetcdfExtractorDialogBase")
        NetcdfExtractorDialogBase.resize(949, 608)
        self.button_box = QtWidgets.QDialogButtonBox(NetcdfExtractorDialogBase)
        self.button_box.setGeometry(QtCore.QRect(580, 550, 341, 32))
        self.button_box.setOrientation(QtCore.Qt.Horizontal)
        self.button_box.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.button_box.setObjectName("button_box")
        self.groupBox = QtWidgets.QGroupBox(NetcdfExtractorDialogBase)
        self.groupBox.setGeometry(QtCore.QRect(10, 20, 521, 69))
        self.groupBox.setObjectName("groupBox")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.groupBox)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.txtSelectedFiles = QtWidgets.QLineEdit(self.groupBox)
        self.txtSelectedFiles.setText("")
        self.txtSelectedFiles.setReadOnly(True)
        self.txtSelectedFiles.setObjectName("txtSelectedFiles")
        self.horizontalLayout.addWidget(self.txtSelectedFiles)
        self.btnSelectFiles = QtWidgets.QPushButton(self.groupBox)
        self.btnSelectFiles.setObjectName("btnSelectFiles")
        self.horizontalLayout.addWidget(self.btnSelectFiles)
        self.verticalLayout_3.addLayout(self.horizontalLayout)
        self.groupBox_2 = QtWidgets.QGroupBox(NetcdfExtractorDialogBase)
        self.groupBox_2.setGeometry(QtCore.QRect(10, 100, 521, 431))
        self.groupBox_2.setObjectName("groupBox_2")
        self.cbSubDatasets = QtWidgets.QComboBox(self.groupBox_2)
        self.cbSubDatasets.setGeometry(QtCore.QRect(10, 20, 501, 41))
        self.cbSubDatasets.setObjectName("cbSubDatasets")
        self.groupBox_3 = QtWidgets.QGroupBox(NetcdfExtractorDialogBase)
        self.groupBox_3.setGeometry(QtCore.QRect(540, 30, 391, 501))
        self.groupBox_3.setObjectName("groupBox_3")
        self.txtMetadata = QtWidgets.QTextBrowser(self.groupBox_3)
        self.txtMetadata.setGeometry(QtCore.QRect(10, 30, 381, 461))
        self.txtMetadata.setObjectName("txtMetadata")

        self.retranslateUi(NetcdfExtractorDialogBase)
        self.button_box.accepted.connect(NetcdfExtractorDialogBase.accept)
        self.button_box.rejected.connect(NetcdfExtractorDialogBase.reject)
        self.cbSubDatasets.currentIndexChanged['int'].connect(NetcdfExtractorDialogBase.accept)
        QtCore.QMetaObject.connectSlotsByName(NetcdfExtractorDialogBase)

    def retranslateUi(self, NetcdfExtractorDialogBase):
        _translate = QtCore.QCoreApplication.translate
        NetcdfExtractorDialogBase.setWindowTitle(_translate("NetcdfExtractorDialogBase", "NetCDF Extractor"))
        self.groupBox.setTitle(_translate("NetcdfExtractorDialogBase", "NetCDF文件"))
        self.btnSelectFiles.setText(_translate("NetcdfExtractorDialogBase", "选择文件"))
        self.groupBox_2.setTitle(_translate("NetcdfExtractorDialogBase", "子数据集"))
        self.groupBox_3.setTitle(_translate("NetcdfExtractorDialogBase", "元数据"))

