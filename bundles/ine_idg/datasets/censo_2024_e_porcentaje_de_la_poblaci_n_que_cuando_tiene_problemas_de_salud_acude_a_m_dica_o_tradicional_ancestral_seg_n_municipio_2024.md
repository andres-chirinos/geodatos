---
type: "Dataset"
title: "Porcentaje de la población que cuando tiene problemas de salud acude a médica(o) tradicional ancestral según Municipio 2024"
description: "Porcentaje de la población que por problemas de salud acude a médica(o) tradicional ancestral."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_d53c1ba5cd51"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_d53c1ba5cd51)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_m_dica_o_tradicional_ancestral_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de la población que cuando tiene problemas de salud acude a médica(o) tradicional ancestral según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_m_dica_o_tradicional_ancestral_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de la población que cuando tiene problemas de salud acude a médica(o) tradicional ancestral según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de la población que cuando tiene problemas de salud acude a médica(o) tradicional ancestral según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_d53c1ba5cd51"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_d53c1ba5cd51/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8055167
      sha256: "e8c425db7124d2e1c8a81d545eac9a9dea8c99269b2982c5967b254cbf31f52c"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_d53c1ba5cd51/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26461098
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_d53c1ba5cd51/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2055291
      sha256: "60feca0de2735f15a2a54a24cc34df3bf34cd54164f82b5524a9c4fe15be9af6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_m_dica_o_tradicional_ancestral_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_m_dica_o_tradicional_ancestral_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_m_dica_o_tradicional_ancestral_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de la población que cuando tiene problemas de salud acude a médica(o) tradicional ancestral según Municipio 2024

Porcentaje de la población que por problemas de salud acude a médica(o) tradicional ancestral.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de la población que cuando tiene problemas de salud acude a médica(o) tradicional ancestral según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_d53c1ba5cd51`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_d53c1ba5cd51)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_m_dica_o_tradicional_ancestral_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_d53c1ba5cd51) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_d53c1ba5cd51`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de la población que cuando tiene problemas de salud acude a médica(o) tradicional ancestral según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_m_dica_o_tradicional_ancestral_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_m_dica_o_tradicional_ancestral_seg_n_municipio_2024/datapackage.json`).
