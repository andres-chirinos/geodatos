---
type: "Dataset"
title: "Porcentaje de Hogares por tipo de tenencia propia de la Vivienda según Municipio 2012"
description: "Porcentaje de hogares que habitan en vivienda propia."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_f951383be201"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_f951383be201)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Porcentaje de Hogares por tipo de tenencia propia de la Vivienda según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Hogares por tipo de tenencia propia de la Vivienda según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Porcentaje de Hogares por tipo de tenencia propia de la Vivienda según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_f951383be201"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_f951383be201/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8052581
      sha256: "20c2083bb3a689f6fb588f836296b02cc2377f7d7656e95305f6ee8cc77e4ce1"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_f951383be201/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26431131
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_f951383be201/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2023702
      sha256: "c77896c4aafc7d2b2439241e3856e01ebbce251c3fa3d2f714550dc539f089fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Hogares por tipo de tenencia propia de la Vivienda según Municipio 2012

Porcentaje de hogares que habitan en vivienda propia.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Porcentaje de Hogares por tipo de tenencia propia de la Vivienda según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_f951383be201`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_f951383be201)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_f951383be201) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_f951383be201`).
[^metadata]: Metadatos de CENSO_2012_E:Porcentaje de Hogares por tipo de tenencia propia de la Vivienda según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2012/datapackage.json`).
