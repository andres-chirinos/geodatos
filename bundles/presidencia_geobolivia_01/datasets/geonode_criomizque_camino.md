---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Camino_ Bolivia"
description: "El mapa muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Mizque, información generada a partir de las Cartas Topográficas del IGM. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_camino"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_camino)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_camino/metadata.json"
    title: "Metadatos de geonode:criomizque_camino en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_camino/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Camino_ Bolivia"
    alt_label:
      - "geonode:criomizque_camino"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criomizque_camino"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_camino/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2950023
      sha256: "2bc0152be50c13fb488f8f38d090e1ec10c207f96b7b7d4f82221ddb567fbb38"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_camino/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6608548
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_camino/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 709070
      sha256: "6b9d7535cf61cbfc4f6f4152e80810560f5489ea3c65e88a6c9fcafa93b9c528"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_camino/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_camino/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_camino/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.7911, -18.733425, -64.114324, -17.495763]
---

# Plan Director Cuenca Río Mizque - Camino_ Bolivia

El mapa muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Mizque, información generada a partir de las Cartas Topográficas del IGM. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_camino`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criomizque_camino`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_camino)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3505
- **Extensión WGS84:** `[-65.7911, -18.733425, -64.114324, -17.495763]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_camino/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_camino) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_camino`).
[^metadata]: Metadatos de geonode:criomizque_camino en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_camino/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_camino/datapackage.json`).
