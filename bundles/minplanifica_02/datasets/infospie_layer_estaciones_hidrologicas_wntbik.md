---
type: "Dataset"
title: "layer_estaciones_hidrologicas_wntbik"
description: "Capa vectorial infospie:layer_estaciones_hidrologicas_wntbik de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_estaciones_hidrologicas_wntbik"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_estaciones_hidrologicas_wntbik)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_hidrologicas_wntbik/metadata.json"
    title: "Metadatos de infospie:layer_estaciones_hidrologicas_wntbik en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_hidrologicas_wntbik/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_estaciones_hidrologicas_wntbik"
    alt_label:
      - "infospie:layer_estaciones_hidrologicas_wntbik"
      - "geodatosbolivia_minplanifica_infospie_layer_estaciones_hidrologicas_wntbik"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_estaciones_hidrologicas_wntbik/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20092
      sha256: "08d76ff044b1bcad8f9006b0bd3d11f0894cd33b4d894b1b1c2f75f9f68ea7cd"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_estaciones_hidrologicas_wntbik/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 96128
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_estaciones_hidrologicas_wntbik/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29853
      sha256: "4da044e795c64e1b95f1debd13228fc463332a137e70fb2b16c903912183e601"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_hidrologicas_wntbik/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_hidrologicas_wntbik/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_hidrologicas_wntbik/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.576897, -21.809141, -62.775299, -10.537236]
---

# layer_estaciones_hidrologicas_wntbik

Capa vectorial infospie:layer_estaciones_hidrologicas_wntbik de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_estaciones_hidrologicas_wntbik`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_estaciones_hidrologicas_wntbik`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_estaciones_hidrologicas_wntbik)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 113
- **Extensión WGS84:** `[-69.576897, -21.809141, -62.775299, -10.537236]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_hidrologicas_wntbik/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_estaciones_hidrologicas_wntbik) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_estaciones_hidrologicas_wntbik`).
[^metadata]: Metadatos de infospie:layer_estaciones_hidrologicas_wntbik en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_hidrologicas_wntbik/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_hidrologicas_wntbik/datapackage.json`).
