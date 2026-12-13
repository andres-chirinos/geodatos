---
type: "Dataset"
title: "Mapa Manzanos Ciudad El Alto Departamento La Paz, Bolivia 2012"
description: "La presente cobertura nos muestra los manzanos de la ciudad de El Alto elaborado por el Instituto Nacional de Estadística en la gestión 2012 para el censo, ubicado en el departamento La Paz. Información obtenida del Viceministerio Defensa Civil - VIDECI en fecha 15 de agosto del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_elalto_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manzanas_elalto_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_elalto_2012/metadata.json"
    title: "Metadatos de geonode:manzanas_elalto_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_elalto_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Manzanos Ciudad El Alto Departamento La Paz, Bolivia 2012"
    alt_label:
      - "geonode:manzanas_elalto_2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_manzanas_elalto_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_elalto_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11069616
      sha256: "5b7992f83bce7b72c7ae1eee489891f3e8ce953d0137a1fc28c768ab70cded41"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_elalto_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28973604
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_elalto_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1804098
      sha256: "b0b26876a3c9df4491c340cc2ca2ac5297fa471c123e919957c9d518c81b09e2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_elalto_2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_elalto_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_elalto_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.319986, -16.636845, -68.128577, -16.445073]
---

# Mapa Manzanos Ciudad El Alto Departamento La Paz, Bolivia 2012

La presente cobertura nos muestra los manzanos de la ciudad de El Alto elaborado por el Instituto Nacional de Estadística en la gestión 2012 para el censo, ubicado en el departamento La Paz. Información obtenida del Viceministerio Defensa Civil - VIDECI en fecha 15 de agosto del 2020.

## Ficha técnica

- **Capa original:** `geonode:manzanas_elalto_2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_manzanas_elalto_2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_elalto_2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17459
- **Extensión WGS84:** `[-68.319986, -16.636845, -68.128577, -16.445073]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_elalto_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manzanas_elalto_2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_elalto_2012`).
[^metadata]: Metadatos de geonode:manzanas_elalto_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_elalto_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_elalto_2012/datapackage.json`).
