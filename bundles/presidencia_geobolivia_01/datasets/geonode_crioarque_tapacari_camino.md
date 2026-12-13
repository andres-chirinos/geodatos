---
type: "Dataset"
title: "Plan Director Cuenca Río Arque y Tapacarí - Caminos_ Bolivia"
description: "El mapa muestra los caminos que existen en el cuenca del río Arque y Tapacarí. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_camino"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_camino)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_camino/metadata.json"
    title: "Metadatos de geonode:crioarque_tapacari_camino en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_camino/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Arque y Tapacarí - Caminos_ Bolivia"
    alt_label:
      - "geonode:crioarque_tapacari_camino"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_camino"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_camino/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2048436
      sha256: "554a4d27ea2ec734854debf7be1d62a79e8f76e5b20044c44aac446025ddac58"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_camino/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4506344
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_camino/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 404224
      sha256: "793cc84f7e8d9bc1788cbb9f63c8aef33dae7a891ea03bb253188e0ec15f262d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_camino/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_camino/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_camino/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.902965, -18.303756, -66.1669, -17.355159]
---

# Plan Director Cuenca Río Arque y Tapacarí - Caminos_ Bolivia

El mapa muestra los caminos que existen en el cuenca del río Arque y Tapacarí. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioarque_tapacari_camino`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_camino`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_camino)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2564
- **Extensión WGS84:** `[-66.902965, -18.303756, -66.1669, -17.355159]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_camino/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_camino) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_camino`).
[^metadata]: Metadatos de geonode:crioarque_tapacari_camino en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_camino/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_camino/datapackage.json`).
