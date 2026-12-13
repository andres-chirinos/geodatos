---
type: "Dataset"
title: "Localización de Lotes Departamento del Beni, Bolivia 2018"
description: "El mapa muestra la localización de los lotes de las principales poblaciones del departamento del Beni, información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a septiembre del 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lotes_beni"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lotes_beni)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lotes_beni/metadata.json"
    title: "Metadatos de geonode:lotes_beni en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lotes_beni/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Lotes Departamento del Beni, Bolivia 2018"
    alt_label:
      - "geonode:lotes_beni"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lotes_beni"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lotes_beni/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3929811
      sha256: "e18d99696847d7f32ce9d8d94a71362209c0c6616c9c13c6cba4ac2ef8725022"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lotes_beni/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18584385
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lotes_beni/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 620344
      sha256: "6587f70e2b599f3fff844ee0a805c3434b0669f76427ed65cce7e8b500bd6fe6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lotes_beni/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lotes_beni/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lotes_beni/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.533297, -15.769177, -61.73516, -12.289559]
---

# Localización de Lotes Departamento del Beni, Bolivia 2018

El mapa muestra la localización de los lotes de las principales poblaciones del departamento del Beni, información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a septiembre del 2018.

## Ficha técnica

- **Capa original:** `geonode:lotes_beni`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lotes_beni`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lotes_beni)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42401
- **Extensión WGS84:** `[-67.533297, -15.769177, -61.73516, -12.289559]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lotes_beni/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lotes_beni) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lotes_beni`).
[^metadata]: Metadatos de geonode:lotes_beni en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lotes_beni/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lotes_beni/datapackage.json`).
