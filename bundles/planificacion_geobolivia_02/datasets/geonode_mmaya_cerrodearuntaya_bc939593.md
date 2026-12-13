---
type: "Dataset"
title: "Cerro de Aruntaya - GAM La Paz"
description: "Información geográfica del Cerro de Aruntaya, creado mediante la Ordenanza Municipal Nº 147/2000 de fecha 26 de septiembre de 2000. Con el fin de conservar y proteger el área declarada como Patrimonio Natural Paisajístico del municipio de La Paz."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrodearuntaya_bc939593"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrodearuntaya_bc939593)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrodearuntaya_bc939593/metadata.json"
    title: "Metadatos de geonode:mmaya_cerrodearuntaya_bc939593 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrodearuntaya_bc939593/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cerro de Aruntaya - GAM La Paz"
    alt_label:
      - "geonode:mmaya_cerrodearuntaya_bc939593"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrodearuntaya_bc939593"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrodearuntaya_bc939593/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5307
      sha256: "8825e795ef143be5eda8d9edf61ff411f8d6c6eb4a7ded924f2609a06dbc5956"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrodearuntaya_bc939593/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1849
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrodearuntaya_bc939593/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17036
      sha256: "4e6bb306a2a2bc78198f347974eebfb54eeea12eefeadcdccb27e7f28b4798f9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrodearuntaya_bc939593/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrodearuntaya_bc939593/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrodearuntaya_bc939593/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.071362, -16.522268, -68.066356, -16.516671]
---

# Cerro de Aruntaya - GAM La Paz

Información geográfica del Cerro de Aruntaya, creado mediante la Ordenanza Municipal Nº 147/2000 de fecha 26 de septiembre de 2000. Con el fin de conservar y proteger el área declarada como Patrimonio Natural Paisajístico del municipio de La Paz.

## Ficha técnica

- **Capa original:** `geonode:mmaya_cerrodearuntaya_bc939593`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrodearuntaya_bc939593`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrodearuntaya_bc939593)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.071362, -16.522268, -68.066356, -16.516671]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrodearuntaya_bc939593/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrodearuntaya_bc939593) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrodearuntaya_bc939593`).
[^metadata]: Metadatos de geonode:mmaya_cerrodearuntaya_bc939593 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrodearuntaya_bc939593/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrodearuntaya_bc939593/datapackage.json`).
