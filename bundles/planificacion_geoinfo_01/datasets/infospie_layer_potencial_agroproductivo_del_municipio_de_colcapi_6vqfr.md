---
type: "Dataset"
title: "Potencial Agroproductivo del Municipio de Colcapirhua -PTDI"
description: "El mapa muestra el potencial agroproductivo en el municipio de Colcapirhua del departamento de Cochabamba"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_agroproductivo_del_munic_50be8032f06f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_agroproductivo_del_munic_50be8032f06f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr/metadata.json"
    title: "Metadatos de infospie:layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Potencial Agroproductivo del Municipio de Colcapirhua -PTDI"
    alt_label:
      - "infospie:layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_agroproductivo_del_munic_50be8032f06f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_agroproductivo_del_munic_50be8032f06f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11583
      sha256: "123588051de5cd4d949a2f2113434d7ba4d15d5c301542d3ad66a429a033664e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_agroproductivo_del_munic_50be8032f06f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32538
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_agroproductivo_del_munic_50be8032f06f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29930
      sha256: "20fcccab2d3c05d2fb581307120dcc7e8e181214273ef0165273f2d823a4e6e9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.255253, -17.429189, -66.207289, -17.349891]
---

# Potencial Agroproductivo del Municipio de Colcapirhua -PTDI

El mapa muestra el potencial agroproductivo en el municipio de Colcapirhua del departamento de Cochabamba

## Ficha técnica

- **Capa original:** `infospie:layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_agroproductivo_del_munic_50be8032f06f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_agroproductivo_del_munic_50be8032f06f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-66.255253, -17.429189, -66.207289, -17.349891]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_agroproductivo_del_munic_50be8032f06f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_agroproductivo_del_munic_50be8032f06f`).
[^metadata]: Metadatos de infospie:layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_agroproductivo_del_municipio_de_colcapi_6vqfr/datapackage.json`).
