---
type: "Dataset"
title: "Unidades_Educativas"
description: "Capa vectorial SaludEducacion:Unidades Educativas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "umsa_iiag"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_saludeducacion_unidades_educativas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_saludeducacion_unidades_educativas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_unidades_educativas/metadata.json"
    title: "Metadatos de SaludEducacion:Unidades Educativas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_unidades_educativas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades_Educativas"
    alt_label:
      - "SaludEducacion:Unidades Educativas"
      - "geodatosbolivia_umsa_iiag_saludeducacion_unidades_educativas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_saludeducacion_unidades_educativas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1122662
      sha256: "86e0d25ae9c009d7a5399c22fb9632243c8c25cacb978c7e0ee14c0092462201"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_saludeducacion_unidades_educativas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7280908
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_saludeducacion_unidades_educativas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 280063
      sha256: "a2044fcc02f83687bfca3b3f00cb2876d9993bc7c5589c56f8ceef83462cd686"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/umsa_iiag.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_unidades_educativas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_unidades_educativas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_unidades_educativas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564774, -22.851732, -57.705265, -10.032903]
---

# Unidades_Educativas

Capa vectorial SaludEducacion:Unidades Educativas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `SaludEducacion:Unidades Educativas`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_saludeducacion_unidades_educativas`](https://archive.org/details/geodatosbolivia_umsa_iiag_saludeducacion_unidades_educativas)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17152
- **Extensión WGS84:** `[-69.564774, -22.851732, -57.705265, -10.032903]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_unidades_educativas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_saludeducacion_unidades_educativas) (`https://archive.org/details/geodatosbolivia_umsa_iiag_saludeducacion_unidades_educativas`).
[^metadata]: Metadatos de SaludEducacion:Unidades Educativas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_unidades_educativas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_unidades_educativas/datapackage.json`).
