---
type: "Dataset"
title: "Tasa de Inmigración Interna según Municipio 2012"
description: "Número de inmigrantes que en promedio y anualmente han llegado a la división administrativa seleccionada, pero que hace 5 años residían en otra diferente, por cada mil habitantes."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Tasa de Inmigración Interna según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Inmigración Interna según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Tasa de Inmigración Interna según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8049247
      sha256: "585fa83d6c7fc656750726bb8db8712ed5cdc4d5d21c65513053b70b87ee2372"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26408314
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1941478
      sha256: "b39d02de08d1b14f0c9210017cc76f0d86d111114d70a167ce35c05fc989dbcb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Tasa de Inmigración Interna según Municipio 2012

Número de inmigrantes que en promedio y anualmente han llegado a la división administrativa seleccionada, pero que hace 5 años residían en otra diferente, por cada mil habitantes.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Tasa de Inmigración Interna según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012`).
[^metadata]: Metadatos de CENSO_2012_E:Tasa de Inmigración Interna según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2012/datapackage.json`).
