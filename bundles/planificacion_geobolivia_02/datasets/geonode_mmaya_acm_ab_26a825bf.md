---
type: "Dataset"
title: "Parque y área Natural de Manejo Integrado Alto Beni - GAM Alto Beni"
description: "Información geográfica del Parque y Área Natural de Manejo Integrado Alto Beni, creada mediante la Ley Municipal Nº 140/2022 de fecha 21 de diciembre 2022. Categorizado como Parque Municipal y Área Natural de Manejo Integrado; tiene como objetivo conservar los ecosistemas de bosques montano de Alto…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_acm_ab_26a825bf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_acm_ab_26a825bf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_acm_ab_26a825bf/metadata.json"
    title: "Metadatos de geonode:mmaya_acm_ab_26a825bf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_acm_ab_26a825bf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque y área Natural de Manejo Integrado Alto Beni - GAM Alto Beni"
    alt_label:
      - "geonode:mmaya_acm_ab_26a825bf"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_acm_ab_26a825bf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_acm_ab_26a825bf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 75773
      sha256: "3a9196446d5e2ce8890065e6b2b561cf7d5d1f079d412f8b3367ae73a28d68e0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_acm_ab_26a825bf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 282877
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_acm_ab_26a825bf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50481
      sha256: "56ea77adec659c0802b3cda5802bc933d433f1ce82fe9c9ab58d253d024979e1"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_acm_ab_26a825bf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_acm_ab_26a825bf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_acm_ab_26a825bf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.612307, -15.824314, -67.191242, -15.458515]
---

# Parque y área Natural de Manejo Integrado Alto Beni - GAM Alto Beni

Información geográfica del Parque y Área Natural de Manejo Integrado Alto Beni, creada mediante la Ley Municipal Nº 140/2022 de fecha 21 de diciembre 2022. Categorizado como Parque Municipal y Área Natural de Manejo Integrado; tiene como objetivo conservar los ecosistemas de bosques montano de Alto Beni, la diversidad biológica que alberga, para el mantenimiento de las funciones ambientales de regulación de los ciclos hidrológicos y la reducción de la vulnerabilidad del municipio a los efectos del cambio climático.

## Ficha técnica

- **Capa original:** `geonode:mmaya_acm_ab_26a825bf`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_acm_ab_26a825bf`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_acm_ab_26a825bf)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-67.612307, -15.824314, -67.191242, -15.458515]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_acm_ab_26a825bf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_acm_ab_26a825bf) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_acm_ab_26a825bf`).
[^metadata]: Metadatos de geonode:mmaya_acm_ab_26a825bf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_acm_ab_26a825bf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_acm_ab_26a825bf/datapackage.json`).
