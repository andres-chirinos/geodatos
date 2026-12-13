---
type: "Dataset"
title: "Mapa Manzanas del Municipio El Alto 2015"
description: "La información geográfica muestra la ubicación y caracteristicas de las manzanas del Municipio de El Alto, con sistema de referencia WGS84, proyeccion UTM Zona 19Sur a escala 1:1000. Obtenida a través de Dirección de Adminstración Territorial y Catastro 2013 y procesada por la Dirección de Ordenami…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_manzanas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_manzanas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_manzanas/metadata.json"
    title: "Metadatos de geonode:elalto_manzanas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_manzanas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Manzanas del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_manzanas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_manzanas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_manzanas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10217955
      sha256: "f101c7fb815156fbe6c5dbe091f34dde731cb63d36b760334b5f6be6b5fc962f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_manzanas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25423391
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_manzanas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2098723
      sha256: "664769fc3a8f9b9ac373cdb524b17aa6f174bc4d38c878a6d52c8d1ddb69b0bc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_manzanas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_manzanas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_manzanas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.290746, -16.633851, -68.145369, -16.447525]
---

# Mapa Manzanas del Municipio El Alto 2015

La información geográfica muestra la ubicación y caracteristicas de las manzanas del Municipio de El Alto, con sistema de referencia WGS84, proyeccion UTM Zona 19Sur a escala 1:1000. Obtenida a través de Dirección de Adminstración Territorial y Catastro 2013 y procesada por la Dirección de Ordenamiento Teritorial y Planificación Estratégica del GAMEA. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_manzanas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_manzanas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_manzanas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17558
- **Extensión WGS84:** `[-68.290746, -16.633851, -68.145369, -16.447525]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_manzanas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_manzanas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_manzanas`).
[^metadata]: Metadatos de geonode:elalto_manzanas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_manzanas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_manzanas/datapackage.json`).
