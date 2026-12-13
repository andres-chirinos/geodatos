---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacani - Límite Cuenca, Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Yacapani ubicada en el Departamento de Santa Cruz, es integrante de la Gran Cuenca del Amazonas y con una superficie de 10.271 Km2, y una altitud media de 1.473 m.s.n.m. bajando desde los 2.759 en los valles cruceños hasta los…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_limite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_limite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_limite/metadata.json"
    title: "Metadatos de geonode:crioyapacani_limite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_limite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacani - Límite Cuenca, Bolivia"
    alt_label:
      - "geonode:crioyapacani_limite"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_limite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_limite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 495935
      sha256: "b716c7a9702974e707afdcd5b172b9e7a1de490bbcbb3d27b2a2bb754eeac539"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_limite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 948545
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_limite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50247
      sha256: "113d11a4d9883e18044db165ffc184d884f15638c49741fb93e1e4ed9ef5aad7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_limite/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_limite/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_limite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.51757, -18.554223, -63.466015, -15.969997]
---

# Plan Director Cuenca Río Yapacani - Límite Cuenca, Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río Yacapani ubicada en el Departamento de Santa Cruz, es integrante de la Gran Cuenca del Amazonas y con una superficie de 10.271 Km2, y una altitud media de 1.473 m.s.n.m. bajando desde los 2.759 en los valles cruceños hasta los 187 m.s.n.m. en la Provincia Ichilo. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioyapacani_limite`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_limite`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_limite)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.51757, -18.554223, -63.466015, -15.969997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_limite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_limite) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_limite`).
[^metadata]: Metadatos de geonode:crioyapacani_limite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_limite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_limite/datapackage.json`).
