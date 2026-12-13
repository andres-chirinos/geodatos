---
type: "Dataset"
title: "Localización Proyectos Plurinacionales (polígonos) del Municipio El Alto 2015"
description: "La Información geográfica muestra la ubicación y características de los Proyectos Plurianuales (polígonos) del Municipio de El Alto con sistema de referencia WGS 84, Proyección UTM Zona 19 Sur a escala 1:1000. obtenida atravez de relevamientos de campo. Información proporcionada del Atlas Geográfic…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_area"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_area)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_area/metadata.json"
    title: "Metadatos de geonode:elalto_proyplurianuales_area en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_area/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Proyectos Plurinacionales (polígonos) del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_proyplurianuales_area"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_area"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_area/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 275745
      sha256: "10055f1ac41fa4d50bfdf12aaa3a34fe9847d8333bd81e203fa78d965d233630"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_area/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 638745
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_area/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 66396
      sha256: "a84f6786252313ca73bd36b3e35d17857c5b6cd35fc3c813c4c72f6174726331"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_area/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_area/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_area/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.276138, -16.634595, -68.140058, -16.457247]
---

# Localización Proyectos Plurinacionales (polígonos) del Municipio El Alto 2015

La Información geográfica muestra la ubicación y características de los Proyectos Plurianuales (polígonos) del Municipio de El Alto con sistema de referencia WGS 84, Proyección UTM Zona 19 Sur a escala 1:1000. obtenida atravez de relevamientos de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_proyplurianuales_area`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_area`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_area)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 78
- **Extensión WGS84:** `[-68.276138, -16.634595, -68.140058, -16.457247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_area/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_area) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_proyplurianuales_area`).
[^metadata]: Metadatos de geonode:elalto_proyplurianuales_area en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_area/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_proyplurianuales_area/datapackage.json`).
