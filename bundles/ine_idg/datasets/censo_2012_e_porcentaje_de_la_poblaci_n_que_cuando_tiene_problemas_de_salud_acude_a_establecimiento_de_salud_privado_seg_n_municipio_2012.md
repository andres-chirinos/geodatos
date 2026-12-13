---
type: "Dataset"
title: "Porcentaje de la Población que cuando tiene problemas de Salud acude a Establecimiento de Salud Privado según Municipio 2012"
description: "Porcentaje de la población que cuando tiene problemas de salud acude a establecimiento de salud privado respecto de la población total. Referida al acceso que tiene la población a establecimientos del sector privado."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_7c65d9ea58a2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_7c65d9ea58a2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_establecimiento_de_salud_privado_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Porcentaje de la Población que cuando tiene problemas de Salud acude a Establecimiento de Salud Privado según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_establecimiento_de_salud_privado_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de la Población que cuando tiene problemas de Salud acude a Establecimiento de Salud Privado según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Porcentaje de la Población que cuando tiene problemas de Salud acude a Establecimiento de Salud Privado según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_7c65d9ea58a2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_7c65d9ea58a2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8053520
      sha256: "689bd243eca7859f5b5adf57bdfef94bb9dfbc7359ebee82813d6891812e0dfe"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_7c65d9ea58a2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26450837
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_7c65d9ea58a2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2056179
      sha256: "4d52d5ff215c4cf6839ca3f70f5333eddb2fee075a2e605b8058821ec74e4a07"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_establecimiento_de_salud_privado_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_establecimiento_de_salud_privado_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_establecimiento_de_salud_privado_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de la Población que cuando tiene problemas de Salud acude a Establecimiento de Salud Privado según Municipio 2012

Porcentaje de la población que cuando tiene problemas de salud acude a establecimiento de salud privado respecto de la población total.
Referida al acceso que tiene la población a establecimientos del sector privado.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Porcentaje de la Población que cuando tiene problemas de Salud acude a Establecimiento de Salud Privado según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_7c65d9ea58a2`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_7c65d9ea58a2)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_establecimiento_de_salud_privado_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_7c65d9ea58a2) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_proble_7c65d9ea58a2`).
[^metadata]: Metadatos de CENSO_2012_E:Porcentaje de la Población que cuando tiene problemas de Salud acude a Establecimiento de Salud Privado según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_establecimiento_de_salud_privado_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_la_poblaci_n_que_cuando_tiene_problemas_de_salud_acude_a_establecimiento_de_salud_privado_seg_n_municipio_2012/datapackage.json`).
