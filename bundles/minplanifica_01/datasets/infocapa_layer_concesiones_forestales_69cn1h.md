---
type: "Dataset"
title: "layer_concesiones_forestales_69cn1h"
description: "Capa vectorial infocapa:layer_concesiones_forestales_69cn1h de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_concesiones_forestales_69cn1h"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_concesiones_forestales_69cn1h)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_concesiones_forestales_69cn1h/metadata.json"
    title: "Metadatos de infocapa:layer_concesiones_forestales_69cn1h en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_concesiones_forestales_69cn1h/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_concesiones_forestales_69cn1h"
    alt_label:
      - "infocapa:layer_concesiones_forestales_69cn1h"
      - "geodatosbolivia_minplanifica_infocapa_layer_concesiones_forestales_69cn1h"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_concesiones_forestales_69cn1h/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 125675
      sha256: "ec9d40b6e091350d350fc421f6d6c5e99a3acdd54e79c034b3ea3c3decbefb7b"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_concesiones_forestales_69cn1h/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 483536
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_concesiones_forestales_69cn1h/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59562
      sha256: "75f85fcafb370f7ceaa7facdee60559646420139e7f9953b53e4c50485e3b1fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_concesiones_forestales_69cn1h/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_concesiones_forestales_69cn1h/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_concesiones_forestales_69cn1h/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.457785, -22.21489, -57.758788, -9.794344]
---

# layer_concesiones_forestales_69cn1h

Capa vectorial infocapa:layer_concesiones_forestales_69cn1h de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_concesiones_forestales_69cn1h`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_concesiones_forestales_69cn1h`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_concesiones_forestales_69cn1h)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 161
- **Extensión WGS84:** `[-69.457785, -22.21489, -57.758788, -9.794344]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_concesiones_forestales_69cn1h/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_concesiones_forestales_69cn1h) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_concesiones_forestales_69cn1h`).
[^metadata]: Metadatos de infocapa:layer_concesiones_forestales_69cn1h en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_concesiones_forestales_69cn1h/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_concesiones_forestales_69cn1h/datapackage.json`).
