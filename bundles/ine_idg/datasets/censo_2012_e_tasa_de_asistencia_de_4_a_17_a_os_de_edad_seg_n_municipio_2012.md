---
type: "Dataset"
title: "Tasa de Asistencia de 4 a 17 años de Edad según Municipio 2012"
description: "Porcentaje de la población entre 4 y 17 años que asiste a algún establecimiento educativo."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Tasa de Asistencia de 4 a 17 años de Edad según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Asistencia de 4 a 17 años de Edad según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Tasa de Asistencia de 4 a 17 años de Edad según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8049651
      sha256: "b74a0fc22aacfb34a26714ca5446414efdecf8348d60241108ebe115db0b2347"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26417773
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1980969
      sha256: "9f0e9349e0d8957b84ee9026340088555ad45d5939f5f72fa9c5d88fd1f31712"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Tasa de Asistencia de 4 a 17 años de Edad según Municipio 2012

Porcentaje de la población entre 4 y 17 años que asiste a algún establecimiento educativo.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Tasa de Asistencia de 4 a 17 años de Edad según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012`).
[^metadata]: Metadatos de CENSO_2012_E:Tasa de Asistencia de 4 a 17 años de Edad según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_asistencia_de_4_a_17_a_os_de_edad_seg_n_municipio_2012/datapackage.json`).
