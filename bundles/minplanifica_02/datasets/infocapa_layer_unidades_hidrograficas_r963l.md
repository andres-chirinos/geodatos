---
type: "Dataset"
title: "layer_unidades_hidrograficas_r963l"
description: "Capa vectorial infocapa:layer_unidades_hidrograficas_r963l de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_r963l"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_r963l)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_r963l/metadata.json"
    title: "Metadatos de infocapa:layer_unidades_hidrograficas_r963l en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_r963l/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_unidades_hidrograficas_r963l"
    alt_label:
      - "infocapa:layer_unidades_hidrograficas_r963l"
      - "geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_r963l"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_r963l/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65610129
      sha256: "f6e945d515edf60ada0f3c3e82441d3f6e9f05ffd07b8e957f4aaf32732fb292"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_r963l/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 230340121
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_r963l/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 11419291
      sha256: "81892dda6d847b2939e32686ad38208b3e535bd260e80af929fb79452ceb0347"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_r963l/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_r963l/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_r963l/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# layer_unidades_hidrograficas_r963l

Capa vectorial infocapa:layer_unidades_hidrograficas_r963l de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_unidades_hidrograficas_r963l`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_r963l`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_r963l)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4171
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_r963l/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_r963l) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_r963l`).
[^metadata]: Metadatos de infocapa:layer_unidades_hidrograficas_r963l en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_r963l/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_r963l/datapackage.json`).
