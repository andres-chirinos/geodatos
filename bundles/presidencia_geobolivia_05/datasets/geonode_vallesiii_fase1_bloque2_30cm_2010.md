---
type: "Dataset"
title: "Mosaico de fotografias aereas Region Valles III Fase 1 - Bloque 2, 2010"
description: "Cobertura de fotografías aéreas de la región de los valles del Departamento de La Paz, correspondiente a las Provincias Ingavi, Los Andes, Pacajes, Aroma, Gualberto Villarroel y Tomas Barron. Capturadas en el año 2010 por la Fase 1 - Bloque 2 del vuelo aerofotogramétrico (Region Valles III) con una…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque2_30cm_2010"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque2_30cm_2010)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque2_30cm_2010/metadata.json"
    title: "Metadatos de geonode:vallesiii_fase1__bloque2_30cm_2010 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque2_30cm_2010/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico de fotografias aereas Region Valles III Fase 1 - Bloque 2, 2010"
    alt_label:
      - "geonode:vallesiii_fase1__bloque2_30cm_2010"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque2_30cm_2010"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque2_30cm_2010/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34132
      sha256: "f6c93748634e55829135e8bf9b463b886c4d674c6c32e71aaf52ff7a0ca8c0fe"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque2_30cm_2010/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 226490
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque2_30cm_2010/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47561
      sha256: "1fa4321f986ff21ad0d8cb394ea7f3bea6effc7124937c149fb788d9d24d3a18"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque2_30cm_2010/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque2_30cm_2010/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque2_30cm_2010/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.98533, -17.663161, -67.404425, -16.414349]
---

# Mosaico de fotografias aereas Region Valles III Fase 1 - Bloque 2, 2010

Cobertura de fotografías aéreas de la región de los valles del Departamento de La Paz, correspondiente a las Provincias Ingavi, Los Andes, Pacajes, Aroma, Gualberto Villarroel y Tomas Barron. Capturadas en el año 2010 por la Fase 1 - Bloque 2 del vuelo aerofotogramétrico (Region Valles III) con una resolución espacial de 30 centímetros.  Elaborado por el Servicio Nacional de Aerofotogrametría (SNA), única entidad autorizada para realizar este tipo de trabajo aéreo.

## Ficha técnica

- **Capa original:** `geonode:vallesiii_fase1__bloque2_30cm_2010`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque2_30cm_2010`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque2_30cm_2010)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 518
- **Extensión WGS84:** `[-68.98533, -17.663161, -67.404425, -16.414349]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque2_30cm_2010/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque2_30cm_2010) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque2_30cm_2010`).
[^metadata]: Metadatos de geonode:vallesiii_fase1__bloque2_30cm_2010 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque2_30cm_2010/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque2_30cm_2010/datapackage.json`).
