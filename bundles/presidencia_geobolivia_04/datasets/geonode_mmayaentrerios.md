---
type: "Dataset"
title: "Área de Conservación Hídrica Municipal Entre Ríos - GAM Entre Ríos"
description: "Información geográfica del Área de Conservación Hídrica Municipal Entre Ríos, creada mediante la Ley Municipal Autonómica Nº 42/2018 de fecha 14 de agosto de 2018, ubicada en la jurisdicción del municipio de Entre Rios del departamento de Tarija."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayaentrerios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayaentrerios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaentrerios/metadata.json"
    title: "Metadatos de geonode:mmayaentrerios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaentrerios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área de Conservación Hídrica Municipal Entre Ríos - GAM Entre Ríos"
    alt_label:
      - "geonode:mmayaentrerios"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmayaentrerios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayaentrerios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27525
      sha256: "3136c23c02a221bc589c54d8e66b214320d11eb78cadc67601d60213308b9011"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayaentrerios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56640
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayaentrerios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28564
      sha256: "04890e5f67fcd9c3d53e21a1484812319b04e0ade094d6c51ef454737b71c197"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaentrerios/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaentrerios/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaentrerios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.431131, -21.772269, -64.102468, -21.079447]
---

# Área de Conservación Hídrica Municipal Entre Ríos - GAM Entre Ríos

Información geográfica del Área de Conservación Hídrica Municipal Entre Ríos, creada mediante la Ley Municipal Autonómica Nº 42/2018 de fecha 14 de agosto de 2018, ubicada en la jurisdicción del municipio de Entre Rios del departamento de Tarija.

## Ficha técnica

- **Capa original:** `geonode:mmayaentrerios`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmayaentrerios`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayaentrerios)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.431131, -21.772269, -64.102468, -21.079447]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaentrerios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayaentrerios) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayaentrerios`).
[^metadata]: Metadatos de geonode:mmayaentrerios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaentrerios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaentrerios/datapackage.json`).
