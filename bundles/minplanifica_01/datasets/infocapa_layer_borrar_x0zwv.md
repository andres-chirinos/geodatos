---
type: "Dataset"
title: "layer_borrar_x0zwv"
description: "Capa vectorial infocapa:layer_borrar_x0zwv de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_borrar_x0zwv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_borrar_x0zwv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_borrar_x0zwv/metadata.json"
    title: "Metadatos de infocapa:layer_borrar_x0zwv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_borrar_x0zwv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_borrar_x0zwv"
    alt_label:
      - "infocapa:layer_borrar_x0zwv"
      - "geodatosbolivia_minplanifica_infocapa_layer_borrar_x0zwv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_borrar_x0zwv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 152695
      sha256: "20378c4187517db0dccb62c26f25a9b401900b7fb254886cbd7a197242a5ac78"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_borrar_x0zwv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 513568
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_borrar_x0zwv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 149528
      sha256: "59fb387b6ed18b327beb663de535529d775301b260587964e593be34b259767c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_borrar_x0zwv/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_borrar_x0zwv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_borrar_x0zwv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.278902, -17.506702, -66.091857, -17.260448]
---

# layer_borrar_x0zwv

Capa vectorial infocapa:layer_borrar_x0zwv de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_borrar_x0zwv`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_borrar_x0zwv`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_borrar_x0zwv)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 478
- **Extensión WGS84:** `[-66.278902, -17.506702, -66.091857, -17.260448]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_borrar_x0zwv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_borrar_x0zwv) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_borrar_x0zwv`).
[^metadata]: Metadatos de infocapa:layer_borrar_x0zwv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_borrar_x0zwv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_borrar_x0zwv/datapackage.json`).
