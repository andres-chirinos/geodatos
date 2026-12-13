---
type: "Dataset"
title: "Mapa de Aukiuta (Casa del Adulto Mayor) Municipio El Alto 2015"
description: "La Información geográfica muestra la ubicación y características de los aukiutas del Municipio de El Alto con sistema de referencia WGS 84, Proyección UTM Zona 19 Sur a escala 1:1000. obtenida atravez de relevamientos de campo. Información obtenida del Altas Geográfico del Municipio de El Alto pres…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_aukita"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_aukita)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_aukita/metadata.json"
    title: "Metadatos de geonode:elalto_aukita en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_aukita/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Aukiuta (Casa del Adulto Mayor) Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_aukita"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_aukita"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_aukita/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5203
      sha256: "19d615c3c1746bbe13c56e6f3a8c15746f7293f88c36c74bbc67f55bd9ae13f1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_aukita/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2490
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_aukita/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18305
      sha256: "fcf1074dddb3b09faf132dd5bc6d6d4a9833f6559d7d957df54e3c2bc0eef0c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_aukita/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_aukita/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_aukita/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.233747, -16.522084, -68.183744, -16.514977]
---

# Mapa de Aukiuta (Casa del Adulto Mayor) Municipio El Alto 2015

La Información geográfica muestra la ubicación y características de los aukiutas del Municipio de El Alto con sistema de referencia WGS 84, Proyección UTM Zona 19 Sur a escala 1:1000. obtenida atravez de relevamientos de campo. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_aukita`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_aukita`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_aukita)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.233747, -16.522084, -68.183744, -16.514977]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_aukita/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_aukita) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_aukita`).
[^metadata]: Metadatos de geonode:elalto_aukita en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_aukita/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_aukita/datapackage.json`).
