---
type: "Dataset"
title: "Parque y Área Natural de Manejo Integrado Alto Beni - GAM Alto Beni"
description: "Información geográfica del Parque y Área Natural de Manejo Integrado Alto Beni, creada mediante la Ley Municipal Nº 140/2022 de fecha 21 de diciembre 2022. Categorizado como Parque Municipal y Área Natural de Manejo Integrado; tiene como objetivo conservar los ecosistemas de bosques montano de Alto…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_acm_ab"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_acm_ab)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_acm_ab/metadata.json"
    title: "Metadatos de geonode:mmaya_acm_ab en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_acm_ab/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque y Área Natural de Manejo Integrado Alto Beni - GAM Alto Beni"
    alt_label:
      - "geonode:mmaya_acm_ab"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_acm_ab"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_acm_ab/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 75613
      sha256: "124a1f403a983277b61b2c2be5c358437f4507853ecdf10d79ae97994b798ccd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_acm_ab/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 282812
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_acm_ab/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50481
      sha256: "56ea77adec659c0802b3cda5802bc933d433f1ce82fe9c9ab58d253d024979e1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_acm_ab/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_acm_ab/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_acm_ab/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.612307, -15.824314, -67.191242, -15.458515]
---

# Parque y Área Natural de Manejo Integrado Alto Beni - GAM Alto Beni

Información geográfica del Parque y Área Natural de Manejo Integrado Alto Beni, creada mediante la Ley Municipal Nº 140/2022 de fecha 21 de diciembre 2022. Categorizado como Parque Municipal y Área Natural de Manejo Integrado; tiene como objetivo conservar los ecosistemas de bosques montano de Alto Beni, la diversidad biológica que alberga, para el mantenimiento de las funciones ambientales de regulación de los ciclos hidrológicos y la reducción de la vulnerabilidad del municipio a los efectos del cambio climático.

## Ficha técnica

- **Capa original:** `geonode:mmaya_acm_ab`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_acm_ab`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_acm_ab)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-67.612307, -15.824314, -67.191242, -15.458515]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_acm_ab/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_acm_ab) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_acm_ab`).
[^metadata]: Metadatos de geonode:mmaya_acm_ab en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_acm_ab/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_acm_ab/datapackage.json`).
