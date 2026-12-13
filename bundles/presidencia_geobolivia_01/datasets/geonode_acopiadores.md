---
type: "Dataset"
title: "Acopiadores de desechos solidos reciclables en las ciudades de La Paz y El Alto _ 2011"
description: "Este mapa representa la ubicación geográfica y tipo de actividades de cada acopiador de desechos sólidos reciclables (tipos y cantidades de reciclables vendidos). Considerando que son aquellas personas o grupo de personas cuyo trabajo consiste en comprar residuos sólidos reciclables a los separador…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_acopiadores"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_acopiadores)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acopiadores/metadata.json"
    title: "Metadatos de geonode:acopiadores en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acopiadores/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Acopiadores de desechos solidos reciclables en las ciudades de La Paz y El Alto _ 2011"
    alt_label:
      - "geonode:acopiadores"
      - "geodatosbolivia_presidencia_geobolivia_geonode_acopiadores"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_acopiadores/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15397
      sha256: "b1457f0f9ca09fb2e66821cc62de7690398aa267001a050581bb3171519ff69d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_acopiadores/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51136
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_acopiadores/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36215
      sha256: "e857b33ae19e201828353d1dc1721a54a9a70de5e376f7000fd0b169528e1c58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acopiadores/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acopiadores/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acopiadores/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.265863, -16.548935, -68.056857, -16.458208]
---

# Acopiadores de desechos solidos reciclables en las ciudades de La Paz y El Alto _ 2011

Este mapa representa la ubicación geográfica y tipo de actividades de cada acopiador de desechos sólidos reciclables (tipos y cantidades de reciclables vendidos). Considerando que son aquellas personas o grupo de personas cuyo trabajo consiste en comprar residuos sólidos reciclables a los separadores y comercializarlos en las distintas industrias que demandan estos residuos. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:acopiadores`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_acopiadores`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_acopiadores)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 134
- **Extensión WGS84:** `[-68.265863, -16.548935, -68.056857, -16.458208]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acopiadores/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_acopiadores) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_acopiadores`).
[^metadata]: Metadatos de geonode:acopiadores en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acopiadores/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acopiadores/datapackage.json`).
