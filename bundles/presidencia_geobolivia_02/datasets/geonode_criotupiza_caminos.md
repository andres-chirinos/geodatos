---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - Caminos_ Bolivia"
description: "Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_caminos/metadata.json"
    title: "Metadatos de geonode:criotupiza_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza - Caminos_ Bolivia"
    alt_label:
      - "geonode:criotupiza_caminos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 459605
      sha256: "4d14fa99d19e1c444b302ce49e6edbc09a9a229c09645047460edfd1ec032040"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1083558
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 136164
      sha256: "9b423fd60ec577ae20b9e5a40465c06181d12e53892a7dd3d238bbcfa45d1292"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.450943, -21.524656, -65.646786, -21.022922]
---

# Plan Director Cuenca Río Tupiza - Caminos_ Bolivia

Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criotupiza_caminos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_caminos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_caminos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1080
- **Extensión WGS84:** `[-66.450943, -21.524656, -65.646786, -21.022922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_caminos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_caminos`).
[^metadata]: Metadatos de geonode:criotupiza_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_caminos/datapackage.json`).
