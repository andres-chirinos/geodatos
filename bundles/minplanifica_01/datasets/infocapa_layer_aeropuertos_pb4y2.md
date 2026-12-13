---
type: "Dataset"
title: "layer_aeropuertos_pb4y2"
description: "Capa vectorial infocapa:layer_aeropuertos_pb4y2 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_aeropuertos_pb4y2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_aeropuertos_pb4y2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_aeropuertos_pb4y2/metadata.json"
    title: "Metadatos de infocapa:layer_aeropuertos_pb4y2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_aeropuertos_pb4y2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_aeropuertos_pb4y2"
    alt_label:
      - "infocapa:layer_aeropuertos_pb4y2"
      - "geodatosbolivia_minplanifica_infocapa_layer_aeropuertos_pb4y2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_aeropuertos_pb4y2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7319
      sha256: "2bfef0b9dde626c6e8170ae0bef45a2f2e00e40d75a747f9b6604de48be90b2f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_aeropuertos_pb4y2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15857
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_aeropuertos_pb4y2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21518
      sha256: "5293fe04ad2c540e20bfd13e53bc3df9b9549efb3dd364b82966c6598ec2597a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_aeropuertos_pb4y2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_aeropuertos_pb4y2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_aeropuertos_pb4y2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.088, -22.770942, -57.820453, -10.822363]
---

# layer_aeropuertos_pb4y2

Capa vectorial infocapa:layer_aeropuertos_pb4y2 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_aeropuertos_pb4y2`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_aeropuertos_pb4y2`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_aeropuertos_pb4y2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-69.088, -22.770942, -57.820453, -10.822363]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_aeropuertos_pb4y2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_aeropuertos_pb4y2) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_aeropuertos_pb4y2`).
[^metadata]: Metadatos de infocapa:layer_aeropuertos_pb4y2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_aeropuertos_pb4y2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_aeropuertos_pb4y2/datapackage.json`).
