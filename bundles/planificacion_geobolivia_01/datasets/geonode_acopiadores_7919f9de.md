---
type: "Dataset"
title: "Acopiadores de desechos solidos reciclables en las ciudades de La Paz y El Alto (2011)"
description: "Ubicación geográfica y tipo de actividades de cada acopiador de desechos sólidos reciclables (tipos y cantidades de reciclables vendidos). Considerando que son aquellas personas o grupo de personas cuyo trabajo consiste en comprar residuos sólidos reciclables a los separadores y comercializarlos en…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_acopiadores_7919f9de"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_acopiadores_7919f9de)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acopiadores_7919f9de/metadata.json"
    title: "Metadatos de geonode:acopiadores_7919f9de en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acopiadores_7919f9de/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Acopiadores de desechos solidos reciclables en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:acopiadores_7919f9de"
      - "geodatosbolivia_planificacion_geobolivia_geonode_acopiadores_7919f9de"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_acopiadores_7919f9de/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14386
      sha256: "83165f60c1ee490292b1692887974c0f73fa70bb9b4cab5ec37af4c6e10cac64"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_acopiadores_7919f9de/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 53038
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_acopiadores_7919f9de/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36215
      sha256: "e857b33ae19e201828353d1dc1721a54a9a70de5e376f7000fd0b169528e1c58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acopiadores_7919f9de/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acopiadores_7919f9de/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acopiadores_7919f9de/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.265863, -16.548935, -68.056857, -16.458208]
---

# Acopiadores de desechos solidos reciclables en las ciudades de La Paz y El Alto (2011)

Ubicación geográfica y tipo de actividades de cada acopiador de desechos sólidos reciclables (tipos y cantidades de reciclables vendidos). Considerando que son aquellas personas o grupo de personas cuyo trabajo consiste en comprar residuos sólidos reciclables a los separadores y comercializarlos en las distintas industrias que demandan estos residuos. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:acopiadores_7919f9de`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_acopiadores_7919f9de`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_acopiadores_7919f9de)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 134
- **Extensión WGS84:** `[-68.265863, -16.548935, -68.056857, -16.458208]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acopiadores_7919f9de/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_acopiadores_7919f9de) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_acopiadores_7919f9de`).
[^metadata]: Metadatos de geonode:acopiadores_7919f9de en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acopiadores_7919f9de/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acopiadores_7919f9de/datapackage.json`).
