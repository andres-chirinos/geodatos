---
type: "Dataset"
title: "Mapa de zonas de riesgo en Bolivia_ 2002"
description: "El presente mapa se elaboró mediante la identificación de las amenazas, el análisis de la vulnerabilidad de los asentamientos humanos para finalmente determinar las zonas de riesgo en el territorio nacional y esta directamente relacionado con el grado de desarrollo de una sociedad, cabe mencionar q…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgos/metadata.json"
    title: "Metadatos de geonode:riesgos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de zonas de riesgo en Bolivia_ 2002"
    alt_label:
      - "geonode:riesgos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_riesgos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4015652
      sha256: "9d5cd33925dcec4a71a865340175e350f744218a939208ca3e56a3f7be65a45c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8222504
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1036463
      sha256: "772a002ec640dffbccdfc9f33992e486ee75022bbeec29ebde36eea6e95a34f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.62049, -22.892281, -57.589981, -10.527921]
---

# Mapa de zonas de riesgo en Bolivia_ 2002

El presente mapa se elaboró mediante la identificación de las amenazas, el análisis de la vulnerabilidad de los asentamientos humanos para finalmente determinar las zonas de riesgo en el territorio nacional y esta directamente relacionado con el grado de desarrollo de una sociedad, cabe mencionar que una amenaza se constituye en riesgo cuando existe una interacción con la vulnerabilidad que tiene el asentamiento humano frente a la amenaza. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:riesgos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_riesgos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.62049, -22.892281, -57.589981, -10.527921]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgos`).
[^metadata]: Metadatos de geonode:riesgos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgos/datapackage.json`).
