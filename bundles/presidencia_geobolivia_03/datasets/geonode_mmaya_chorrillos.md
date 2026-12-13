---
type: "Dataset"
title: "Área Protegida Municipal del Santuario del Agua de Chorrillos - GAM Samaipata"
description: "Información geográfica Área Protegida Municipal del Santuario del Agua de Chorrillos, creada a través de la Ley Municipal Nº 08/2017 de fecha 04 de abril de 2017. Ubicada en la jurisdicción del municipio de Samaipata del departamento de Santa Cruz, así como todo su ecosistema, el cual, considerado…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chorrillos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chorrillos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chorrillos/metadata.json"
    title: "Metadatos de geonode:mmaya_chorrillos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chorrillos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal del Santuario del Agua de Chorrillos - GAM Samaipata"
    alt_label:
      - "geonode:mmaya_chorrillos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chorrillos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chorrillos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3770
      sha256: "e91fddd8590c56477db1e62513e14407a73a8df162b9ab04034c3af786775fe4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chorrillos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3693
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chorrillos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17276
      sha256: "c28fc361baa17d64396a0a7cea55e5e9d53f530b3c39daa2aff53f07dea337cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chorrillos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chorrillos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chorrillos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.866512, -18.155306, -63.857654, -18.14618]
---

# Área Protegida Municipal del Santuario del Agua de Chorrillos - GAM Samaipata

Información geográfica Área Protegida Municipal del Santuario del Agua de Chorrillos, creada a través de la Ley Municipal Nº 08/2017 de fecha 04 de abril de 2017. Ubicada en la jurisdicción del municipio de Samaipata del departamento de Santa Cruz, así como todo su ecosistema, el cual, considerado de vital importancia para asegurar la función hídrica de esta vertiente, importante para la provisión de agua para consumo de la población local.

## Ficha técnica

- **Capa original:** `geonode:mmaya_chorrillos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chorrillos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chorrillos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.866512, -18.155306, -63.857654, -18.14618]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chorrillos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chorrillos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chorrillos`).
[^metadata]: Metadatos de geonode:mmaya_chorrillos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chorrillos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chorrillos/datapackage.json`).
