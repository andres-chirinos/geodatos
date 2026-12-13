---
type: "Dataset"
title: "Mapa Cobertura de Alcantarillado 2008 del Municipio El Alto"
description: "La información geográfica muestra la ubicación y características de la cobertura de alcantarillado del año 2008 del Municipio de El Alto, a escala 1:1000. obtenida a través de relevamiento de campo. Información del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestruct…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_alcantarillado2008"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_alcantarillado2008)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_alcantarillado2008/metadata.json"
    title: "Metadatos de geonode:elalto_alcantarillado2008 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_alcantarillado2008/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Cobertura de Alcantarillado 2008 del Municipio El Alto"
    alt_label:
      - "geonode:elalto_alcantarillado2008"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_alcantarillado2008"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_alcantarillado2008/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8217
      sha256: "4c1d677ac4b1b638a9301492848f9db31b4efd688e4447a8bd230912704fd70f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_alcantarillado2008/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14286
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_alcantarillado2008/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27222
      sha256: "549e29188ba4b6af7388d97811858333e9786d14a49e969f301c8aa7217423a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_alcantarillado2008/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_alcantarillado2008/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_alcantarillado2008/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.260689, -16.571438, -68.144721, -16.454256]
---

# Mapa Cobertura de Alcantarillado 2008 del Municipio El Alto

La información geográfica muestra la ubicación y características de la cobertura de alcantarillado del año 2008 del Municipio de El Alto, a escala 1:1000. obtenida a través de relevamiento de campo. Información del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_alcantarillado2008`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_alcantarillado2008`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_alcantarillado2008)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.260689, -16.571438, -68.144721, -16.454256]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_alcantarillado2008/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_alcantarillado2008) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_alcantarillado2008`).
[^metadata]: Metadatos de geonode:elalto_alcantarillado2008 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_alcantarillado2008/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_alcantarillado2008/datapackage.json`).
