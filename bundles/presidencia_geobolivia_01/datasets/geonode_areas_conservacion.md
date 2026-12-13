---
type: "Dataset"
title: "Mapa Área de Conservación Sudamérica COSIPLAN_ 2015"
description: "Polígonos que representan la ubicación y extensión geográfica de las áreas de conservación. Incluye áreas bajo status de conservación legal (Parques nacionales, reservas naturales, paisajes y ecosistemas protegidos entre otras. No incluye áreas de Pueblos Originarios. Brinda información acerca de:…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_conservacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_conservacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_conservacion/metadata.json"
    title: "Metadatos de geonode:areas_conservacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_conservacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Área de Conservación Sudamérica COSIPLAN_ 2015"
    alt_label:
      - "geonode:areas_conservacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_conservacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_conservacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 84118788
      sha256: "3976a72adf834de29e126083223f8387dfddb1a923321ca39697cf9dada3812f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_conservacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 167039382
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_conservacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4800498
      sha256: "e0a2ee620e01d4ed6be676b3fdb35aa9f211177b7532ca433cfa1797e62de402"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_conservacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_conservacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_conservacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-109.438186, -56.53535, -32.392341, 15.880548]
---

# Mapa Área de Conservación Sudamérica COSIPLAN_ 2015

Polígonos que representan la ubicación y extensión geográfica de las áreas de conservación. Incluye áreas bajo status de conservación legal (Parques nacionales, reservas naturales, paisajes y ecosistemas protegidos entre otras. No incluye áreas de Pueblos Originarios. Brinda información acerca de: nombre, categoría de conservación y gestión, situación internacional, etc.

## Ficha técnica

- **Capa original:** `geonode:areas_conservacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_conservacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_conservacion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2449
- **Extensión WGS84:** `[-109.438186, -56.53535, -32.392341, 15.880548]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_conservacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_conservacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_conservacion`).
[^metadata]: Metadatos de geonode:areas_conservacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_conservacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_conservacion/datapackage.json`).
