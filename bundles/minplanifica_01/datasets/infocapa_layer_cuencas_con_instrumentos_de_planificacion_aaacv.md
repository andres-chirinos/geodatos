---
type: "Dataset"
title: "layer_cuencas_con_instrumentos_de_planificacion_aaacv"
description: "Capa vectorial infocapa:layer_cuencas_con_instrumentos_de_planificacion_aaacv de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/metadata.json"
    title: "Metadatos de infocapa:layer_cuencas_con_instrumentos_de_planificacion_aaacv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_cuencas_con_instrumentos_de_planificacion_aaacv"
    alt_label:
      - "infocapa:layer_cuencas_con_instrumentos_de_planificacion_aaacv"
      - "geodatosbolivia_minplanifica_infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4325327
      sha256: "c4bb5f81bc427df5dd04dc182c2fa39d72b46229dccfcbc65665e9653fc2e9af"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16601355
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 682895
      sha256: "aa883ef21e1b4f7e30c636e3cf5854f83d1527a276044398508b68e69ff54b28"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.365902, -22.880079, -60.244989, -11.002145]
---

# layer_cuencas_con_instrumentos_de_planificacion_aaacv

Capa vectorial infocapa:layer_cuencas_con_instrumentos_de_planificacion_aaacv de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_cuencas_con_instrumentos_de_planificacion_aaacv`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 378
- **Extensión WGS84:** `[-69.365902, -22.880079, -60.244989, -11.002145]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv`).
[^metadata]: Metadatos de infocapa:layer_cuencas_con_instrumentos_de_planificacion_aaacv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_con_instrumentos_de_planificacion_aaacv/datapackage.json`).
