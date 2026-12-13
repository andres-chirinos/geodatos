---
type: "Dataset"
title: "Mapa del potencial forestal del departamento de Santa Cruz_ Bolivia 2008"
description: "El presente mapa representa la zonas del departamento de Santa Cruz que pueden sostener adecuadamente el desarrollo de bosques naturales en equilibrio con las condiciones ambientales existentes en cada zona. Elaborado por el Plan Productivo Departamental con inclusión Económica, Secretaria de Desar…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_forestal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_potencial_forestal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_forestal/metadata.json"
    title: "Metadatos de geonode:potencial_forestal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_forestal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del potencial forestal del departamento de Santa Cruz_ Bolivia 2008"
    alt_label:
      - "geonode:potencial_forestal"
      - "geodatosbolivia_presidencia_geobolivia_geonode_potencial_forestal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_forestal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16720510
      sha256: "511bd7e8fe1d8ff41d73a68a480c83a627dab2481279fc03bd2528c58bbb2293"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_forestal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47728839
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_forestal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 10842784
      sha256: "0a51dc8ca9ceff49e693cd1445c1f060c3ad2286261da38ab7a0525ed80fc66a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_forestal/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_forestal/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_forestal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.838272, -20.469907, -57.453496, -13.4728]
---

# Mapa del potencial forestal del departamento de Santa Cruz_ Bolivia 2008

El presente mapa representa la zonas del departamento de Santa Cruz que pueden sostener adecuadamente el desarrollo de bosques naturales en equilibrio con las condiciones ambientales existentes en cada zona. Elaborado por el Plan Productivo Departamental con inclusión Económica, Secretaria de Desarrollo Productivo, Gobierno Autonomo Departamental de Santa Cruz, diciembre 2008 a escala 1:500.000.

## Ficha técnica

- **Capa original:** `geonode:potencial_forestal`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_potencial_forestal`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_forestal)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15507
- **Extensión WGS84:** `[-64.838272, -20.469907, -57.453496, -13.4728]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_forestal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_potencial_forestal) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_forestal`).
[^metadata]: Metadatos de geonode:potencial_forestal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_forestal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_forestal/datapackage.json`).
