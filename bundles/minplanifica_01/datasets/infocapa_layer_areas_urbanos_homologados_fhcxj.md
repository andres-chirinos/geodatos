---
type: "Dataset"
title: "layer_areas_urbanos_homologados_fhcxj"
description: "Capa vectorial infocapa:layer_areas_urbanos_homologados_fhcxj de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_fhcxj"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_fhcxj)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_fhcxj/metadata.json"
    title: "Metadatos de infocapa:layer_areas_urbanos_homologados_fhcxj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_fhcxj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_urbanos_homologados_fhcxj"
    alt_label:
      - "infocapa:layer_areas_urbanos_homologados_fhcxj"
      - "geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_fhcxj"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_fhcxj/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1196588
      sha256: "370e0ab3d8744350a568ee03c322f6b71504c168700d3dfac92416ec4feaa9c1"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_fhcxj/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2649867
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_fhcxj/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 112788
      sha256: "192fcefe60dd5576c37813fc494ebf4e9320b63d4b797aadad75aad6156356b6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_fhcxj/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_fhcxj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_fhcxj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.257683, -22.780479, -57.696845, -10.199783]
---

# layer_areas_urbanos_homologados_fhcxj

Capa vectorial infocapa:layer_areas_urbanos_homologados_fhcxj de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_areas_urbanos_homologados_fhcxj`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_fhcxj`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_fhcxj)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 511
- **Extensión WGS84:** `[-69.257683, -22.780479, -57.696845, -10.199783]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_fhcxj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_fhcxj) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_fhcxj`).
[^metadata]: Metadatos de infocapa:layer_areas_urbanos_homologados_fhcxj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_fhcxj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_fhcxj/datapackage.json`).
