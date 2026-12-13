---
type: "Dataset"
title: "Mapa Cobertura y Uso Actual de la Tierra del Municipio El Alto 2015"
description: "La información de Cobertura y Uso Actual de la Tierra muestra la clasificación de uso de suelo y su respectiva descripción, con sistema de referencia WGS 84, proyección UTM 19 Sur, a escala 1: 15000, obtenida del Vice Ministerio de Tierras año 2012. Información proporcionada del Atlas Geográfico de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_uso_actual"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_uso_actual)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_uso_actual/metadata.json"
    title: "Metadatos de geonode:elalto_uso_actual en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_uso_actual/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Cobertura y Uso Actual de la Tierra del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_uso_actual"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_uso_actual"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_uso_actual/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 67597
      sha256: "a8835ce110d054bd16db71bd162379b27cc191aedc279cf88a50804830baf691"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_uso_actual/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 165663
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_uso_actual/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53478
      sha256: "354dfac17aba576d3a75d8fa3d2e9340a37084fe1565528dcc0f0f8664748526"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_uso_actual/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_uso_actual/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_uso_actual/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.32013, -16.666984, -68.128809, -16.278679]
---

# Mapa Cobertura y Uso Actual de la Tierra del Municipio El Alto 2015

La información de Cobertura y Uso Actual de la Tierra muestra la clasificación de uso de suelo y su respectiva descripción, con sistema de referencia WGS 84, proyección UTM 19 Sur, a escala 1: 15000, obtenida del Vice Ministerio de Tierras año 2012. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_uso_actual`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_uso_actual`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_uso_actual)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.32013, -16.666984, -68.128809, -16.278679]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_uso_actual/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_uso_actual) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_uso_actual`).
[^metadata]: Metadatos de geonode:elalto_uso_actual en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_uso_actual/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_uso_actual/datapackage.json`).
