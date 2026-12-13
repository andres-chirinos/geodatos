---
type: "Dataset"
title: "Población con Tenencia de Cédula de Identidad Boliviana según Municipio 2012"
description: "Porcentaje de personas que se encuentran registradas en la oficialía de identificación y cuentan con cedula de identidad boliviana o cedula boliviana de extranjero."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "ine_idg"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boli_1a7d48665bbd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boli_1a7d48665bbd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boliviana_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Población con Tenencia de Cédula de Identidad Boliviana según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boliviana_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población con Tenencia de Cédula de Identidad Boliviana según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Población con Tenencia de Cédula de Identidad Boliviana según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boli_1a7d48665bbd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boli_1a7d48665bbd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8050588
      sha256: "76bc703aae10aacf08da33660a35d220ab5cf00cf6bc6bfbc898bb59d608274a"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boli_1a7d48665bbd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26418190
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boli_1a7d48665bbd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1946187
      sha256: "49cd3df82a7e2c91caf0d146d3b2f92a313e80effb4314cf82f6cfc2248eb968"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/ine_idg.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boliviana_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boliviana_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boliviana_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Población con Tenencia de Cédula de Identidad Boliviana según Municipio 2012

Porcentaje de personas que se encuentran registradas en la oficialía de identificación y cuentan con cedula de identidad boliviana o cedula boliviana de extranjero.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Población con Tenencia de Cédula de Identidad Boliviana según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boli_1a7d48665bbd`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boli_1a7d48665bbd)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boliviana_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boli_1a7d48665bbd) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boli_1a7d48665bbd`).
[^metadata]: Metadatos de CENSO_2012_E:Población con Tenencia de Cédula de Identidad Boliviana según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boliviana_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_poblaci_n_con_tenencia_de_c_dula_de_identidad_boliviana_seg_n_municipio_2012/datapackage.json`).
