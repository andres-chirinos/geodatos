---
type: "Dataset"
title: "Localización Proyectos Plurinacionales (líneas) del Municipio El Alto 2015"
description: "La Información geográfica muestra la ubicación y características de los Proyectos Plurianuales (líneas) del Municipio de El Alto con sistema de referencia WGS 84, proyección UTM zona 19 Sur a escala 1:1000, obtenida atravez de relevamientos de campo. Información proporcionada del Atlas Geográfico d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_linea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_linea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_linea/metadata.json"
    title: "Metadatos de geonode:elalto_proyplurianuales_linea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_linea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Proyectos Plurinacionales (líneas) del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_proyplurianuales_linea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_linea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_linea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54555
      sha256: "1c7ca188184560fd0a4bc5a27b935de305ac0cae140cf730c15bc93644458218"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_linea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 120129
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_linea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45442
      sha256: "facc8b3f53e015518c75b9727def01598e29003683465d6616b5876ce0ed1367"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_linea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_linea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_linea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.254511, -16.588714, -68.156102, -16.457284]
---

# Localización Proyectos Plurinacionales (líneas) del Municipio El Alto 2015

La Información geográfica muestra la ubicación y características de los Proyectos Plurianuales (líneas) del Municipio de El Alto con sistema de referencia WGS 84, proyección UTM zona 19 Sur a escala 1:1000, obtenida atravez de relevamientos de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_proyplurianuales_linea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_linea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_linea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-68.254511, -16.588714, -68.156102, -16.457284]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_linea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_linea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_linea`).
[^metadata]: Metadatos de geonode:elalto_proyplurianuales_linea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_linea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_linea/datapackage.json`).
