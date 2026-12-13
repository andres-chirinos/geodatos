---
type: "Dataset"
title: "Plan Director Cuenca Río San Pedro - Caminos, Bolivia"
description: "El mapa muestra los diferentes tipos de caminos que existe en la cuenca del río San Pedro estos son: Principal o Carretero, Secundario o Vecinal, Senda, Rodera o Vereda. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_camino"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_camino)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_camino/metadata.json"
    title: "Metadatos de geonode:criosanpedro_camino en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_camino/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río San Pedro - Caminos, Bolivia"
    alt_label:
      - "geonode:criosanpedro_camino"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_camino"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_camino/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4105088
      sha256: "fce72d20bde29dd4f70fb54b51041a46df3e569a5f7eeb7c92519a32d7a6e9bf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_camino/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9382530
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_camino/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 928996
      sha256: "1fb60070b124692f7df377ca9d02341d1fd4813407efd2056f1d5099b77dc13f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_camino/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_camino/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_camino/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.841608, -19.145537, -65.358681, -17.891495]
---

# Plan Director Cuenca Río San Pedro - Caminos, Bolivia

El mapa muestra los diferentes tipos de caminos que existe en la cuenca del río San Pedro estos son: Principal o Carretero, Secundario o Vecinal, Senda, Rodera o Vereda. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:criosanpedro_camino`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_camino`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_camino)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7256
- **Extensión WGS84:** `[-66.841608, -19.145537, -65.358681, -17.891495]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_camino/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_camino) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_camino`).
[^metadata]: Metadatos de geonode:criosanpedro_camino en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_camino/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_camino/datapackage.json`).
