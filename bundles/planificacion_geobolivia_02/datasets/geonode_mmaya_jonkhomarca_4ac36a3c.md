---
type: "Dataset"
title: "Jonkhomarca - GAM La Paz"
description: "Información geográfica de Jonkhomarca, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_jonkhomarca_4ac36a3c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_jonkhomarca_4ac36a3c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_jonkhomarca_4ac36a3c/metadata.json"
    title: "Metadatos de geonode:mmaya_jonkhomarca_4ac36a3c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_jonkhomarca_4ac36a3c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Jonkhomarca - GAM La Paz"
    alt_label:
      - "geonode:mmaya_jonkhomarca_4ac36a3c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_jonkhomarca_4ac36a3c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_jonkhomarca_4ac36a3c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6816
      sha256: "5b7608626d2c178c50330cf19a9b9e504c3840c3ff8fc6b3c648eddbd6fd3c79"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_jonkhomarca_4ac36a3c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5860
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_jonkhomarca_4ac36a3c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17854
      sha256: "634560fd8bbe67f15456b0f19c53202767f973a7deb5c00477587c8c78e7a62c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_jonkhomarca_4ac36a3c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_jonkhomarca_4ac36a3c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_jonkhomarca_4ac36a3c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.056516, -16.523558, -68.042678, -16.508955]
---

# Jonkhomarca - GAM La Paz

Información geográfica de Jonkhomarca, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_jonkhomarca_4ac36a3c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_jonkhomarca_4ac36a3c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_jonkhomarca_4ac36a3c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.056516, -16.523558, -68.042678, -16.508955]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_jonkhomarca_4ac36a3c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_jonkhomarca_4ac36a3c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_jonkhomarca_4ac36a3c`).
[^metadata]: Metadatos de geonode:mmaya_jonkhomarca_4ac36a3c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_jonkhomarca_4ac36a3c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_jonkhomarca_4ac36a3c/datapackage.json`).
