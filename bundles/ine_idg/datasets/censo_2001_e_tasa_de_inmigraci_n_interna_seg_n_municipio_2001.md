---
type: "Dataset"
title: "Tasa de Inmigración Interna según Municipio 2001"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/metadata.json"
    title: "Metadatos de CENSO_2001_E:Tasa de Inmigración Interna según Municipio 2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Inmigración Interna según Municipio 2001"
    alt_label:
      - "CENSO_2001_E:Tasa de Inmigración Interna según Municipio 2001"
      - "geodatosbolivia_ine_idg_censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8049344
      sha256: "000f0537fa9bb38488c2258042f8a0c0f9386f26f1aadf4333cf385f46570a77"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26408449
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1945759
      sha256: "f05c642ea405cc678164de1fc2433484a1f15623b63ffc88439bdaaa07e21666"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Tasa de Inmigración Interna según Municipio 2001

Número de inmigrantes que en promedio y anualmente han llegado a la división administrativa seleccionada, pero que hace 5 años residían en otra diferente, por cada mil habitantes.

## Ficha técnica

- **Capa original:** `CENSO_2001_E:Tasa de Inmigración Interna según Municipio 2001`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001`).
[^metadata]: Metadatos de CENSO_2001_E:Tasa de Inmigración Interna según Municipio 2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_tasa_de_inmigraci_n_interna_seg_n_municipio_2001/datapackage.json`).
