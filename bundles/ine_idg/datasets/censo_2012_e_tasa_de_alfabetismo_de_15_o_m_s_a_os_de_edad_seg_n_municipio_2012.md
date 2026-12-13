---
type: "Dataset"
title: "Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2012"
description: "Porcentaje de la población entre 15 o más años de edad que sabe leer y escribir."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_13fccc56987b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_13fccc56987b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_13fccc56987b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_13fccc56987b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8050987
      sha256: "2ec2109b89eb67836ffb10446b543b872decfc29ba48fd24e3c039cd8852c20c"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_13fccc56987b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26419012
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_13fccc56987b/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2012

Porcentaje de la población entre 15 o más años de edad que sabe leer y escribir.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_13fccc56987b`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_13fccc56987b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_13fccc56987b) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_13fccc56987b`).
[^metadata]: Metadatos de CENSO_2012_E:Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2012/datapackage.json`).
