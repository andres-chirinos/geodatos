---
type: "Dataset"
title: "Producción de Maíz en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo, el área principal se extiende desde municipios que se ubican al este de la zona de los Valles Cerrados, abarcando también (hacia…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_maiz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_maiz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maiz/metadata.json"
    title: "Metadatos de geonode:maiz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maiz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Maíz en el Departamento de La Paz"
    alt_label:
      - "geonode:maiz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_maiz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_maiz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1354590
      sha256: "8fa1646c3af9068e4672ae26be2604976ce517bb2c605950d72dbad0bdd565bc"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_maiz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3248488
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_maiz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 184870
      sha256: "e51e735ec3f9f1369cba0de3517ffd78e1c9289e1783cfef5ece3739265d4379"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maiz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maiz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maiz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364394, -17.63193, -66.732113, -11.849681]
---

# Producción de Maíz en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo, el área principal se extiende desde municipios que se ubican al este de la zona de los Valles Cerrados, abarcando también (hacia el norte) municipios de la zona de los Yungas del Norte (nor-oeste) hasta alcanzar los municipios de la zona de la Amazonia al norte. Otra área importante se ubica al sur- este de la zona de los Yungas del Norte, abarcando también hacia el sur, municipios de la zona de los Valles Cerrados. Son 10 los municipios con mayor producción (61%) donde sobresale el municipio de Inquisivi con el 9%.

## Ficha técnica

- **Capa original:** `geonode:maiz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_maiz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_maiz)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-69.364394, -17.63193, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maiz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_maiz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_maiz`).
[^metadata]: Metadatos de geonode:maiz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maiz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maiz/datapackage.json`).
