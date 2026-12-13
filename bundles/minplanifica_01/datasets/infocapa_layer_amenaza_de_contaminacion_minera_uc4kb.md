---
type: "Dataset"
title: "layer_amenaza_de_contaminacion_minera_uc4kb"
description: "Capa vectorial infocapa:layer_amenaza_de_contaminacion_minera_uc4kb de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_contaminacion_minera_uc4kb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_contaminacion_minera_uc4kb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/metadata.json"
    title: "Metadatos de infocapa:layer_amenaza_de_contaminacion_minera_uc4kb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-07-18T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_amenaza_de_contaminacion_minera_uc4kb"
    alt_label:
      - "infocapa:layer_amenaza_de_contaminacion_minera_uc4kb"
      - "geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_contaminacion_minera_uc4kb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1195240
      sha256: "07e4c159e033534089539433f15c41d3a642b8554eb3afc568e23f6697434982"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3787465
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 169387
      sha256: "39d5c3e874c802598d502f854bbfab39721ab70de48f65bc1f7573b0bf190c71"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538284, -16.420646, -67.226701, -15.099481]
---

# layer_amenaza_de_contaminacion_minera_uc4kb

Capa vectorial infocapa:layer_amenaza_de_contaminacion_minera_uc4kb de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_amenaza_de_contaminacion_minera_uc4kb`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_contaminacion_minera_uc4kb`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_contaminacion_minera_uc4kb)[^archive]
- **Fecha de archivado:** `2026-07-18`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 196
- **Extensión WGS84:** `[-68.538284, -16.420646, -67.226701, -15.099481]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_contaminacion_minera_uc4kb) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_contaminacion_minera_uc4kb`).
[^metadata]: Metadatos de infocapa:layer_amenaza_de_contaminacion_minera_uc4kb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_contaminacion_minera_uc4kb/datapackage.json`).
