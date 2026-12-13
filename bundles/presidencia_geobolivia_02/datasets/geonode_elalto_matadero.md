---
type: "Dataset"
title: "Localización Matadero del Municipio El Alto 2015"
description: "La información geográfica muestra la ubicación del matadero del Municipio de El Alto, a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_matadero"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_matadero)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_matadero/metadata.json"
    title: "Metadatos de geonode:elalto_matadero en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_matadero/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Matadero del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_matadero"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_matadero"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_matadero/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4113
      sha256: "36422947b6f50d09cf057afaad3703af7571be81551e88aa579dbbbbdb3aaca1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_matadero/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1467
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_matadero/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16816
      sha256: "d8b7c9cac0b2fd207d443c857faf64ed5a2c71c543f028565ad6347951471010"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_matadero/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_matadero/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_matadero/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.188167, -16.500716, -68.185719, -16.497079]
---

# Localización Matadero del Municipio El Alto 2015

La información geográfica muestra la ubicación del matadero del Municipio de El Alto, a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_matadero`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_matadero`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_matadero)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.188167, -16.500716, -68.185719, -16.497079]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_matadero/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_matadero) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_matadero`).
[^metadata]: Metadatos de geonode:elalto_matadero en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_matadero/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_matadero/datapackage.json`).
