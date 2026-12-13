---
type: "Dataset"
title: "Mapa de velocidad media anual del viento en Bolivia_ 2008"
description: "El presente mapa muestra información referente al comportamiento de la velocidad media anual del viento (m/s) en Bolivia, componente principal en la elaboración del mapa eólico. Elaborado para el Viceministerio de Electricidad y Energías Alternativas por la entidad Transportadora de Electricidad (T…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eolico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eolico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eolico/metadata.json"
    title: "Metadatos de geonode:eolico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eolico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de velocidad media anual del viento en Bolivia_ 2008"
    alt_label:
      - "geonode:eolico"
      - "geodatosbolivia_presidencia_geobolivia_geonode_eolico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eolico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 899940
      sha256: "8e55e9425a8a243e2af599cb13c6660796d7bef476bf28471b916b240f9ddb57"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eolico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1977969
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eolico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179017
      sha256: "f0c27443b28ca96b9324dd218d65303e019f6cbabe14a7a46574d64e722dfbab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eolico/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eolico/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eolico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Mapa de velocidad media anual del viento en Bolivia_ 2008

El presente mapa muestra información referente al comportamiento de la velocidad media anual del viento (m/s) en Bolivia, componente principal en la elaboración del mapa eólico. Elaborado para el Viceministerio de Electricidad y Energías Alternativas por la entidad Transportadora de Electricidad (TDE) conforme a datos del SENAMHI (Servicio Nacional de Meteorología e Hidrología) y el método Kriging empleado para la interpolación de datos dispersos, en el año 2008 a escala 1: 2500000.

## Ficha técnica

- **Capa original:** `geonode:eolico`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_eolico`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eolico)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 61
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eolico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eolico) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eolico`).
[^metadata]: Metadatos de geonode:eolico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eolico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eolico/datapackage.json`).
