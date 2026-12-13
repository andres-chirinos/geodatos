---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Proyectos Agropecuarios_ Bolivia"
description: "El mapa muestra los 47 proyectos agropecuarios realizados en el Cuenca del Río Bermejo del departamento de Tarija, desde 2010 al 2017, son parte del Programa Empoderar del Viceministerio de Desarrollo Rural y Agropecuario (VDRA), los tipos de producción son: Agrario, Apicultor, Avicultor, Floricult…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_agropecuario"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_agropecuario)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_agropecuario/metadata.json"
    title: "Metadatos de geonode:cbermejo_agropecuario en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_agropecuario/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Proyectos Agropecuarios_ Bolivia"
    alt_label:
      - "geonode:cbermejo_agropecuario"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_agropecuario"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_agropecuario/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10843
      sha256: "c5b5cf9e7172256ee80715f0642082bb02d1469ca97f6bee0f9294fff280191d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_agropecuario/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28039
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_agropecuario/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31637
      sha256: "0596bfce6f4d4c59bdcca87ed03f0048f6a4121fe11fa79699dd1a1d2c55bf93"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_agropecuario/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_agropecuario/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_agropecuario/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.883667, -22.357309, -63.925098, -21.285839]
---

# Plan Director Cuenca Río Bermejo - Proyectos Agropecuarios_ Bolivia

El mapa muestra los 47 proyectos agropecuarios realizados en el Cuenca del Río Bermejo del departamento de Tarija, desde 2010 al 2017, son parte del Programa Empoderar del Viceministerio de Desarrollo Rural y Agropecuario (VDRA), los tipos de producción son: Agrario, Apicultor, Avicultor, Floricultura, Pecuario, Piscicultor y otros. Información obtenida del del Viceministerio de Recursos Hídricos y Riego, ha agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:cbermejo_agropecuario`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_agropecuario`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_agropecuario)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-64.883667, -22.357309, -63.925098, -21.285839]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_agropecuario/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_agropecuario) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_agropecuario`).
[^metadata]: Metadatos de geonode:cbermejo_agropecuario en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_agropecuario/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_agropecuario/datapackage.json`).
