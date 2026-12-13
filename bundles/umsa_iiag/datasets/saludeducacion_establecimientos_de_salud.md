---
type: "Dataset"
title: "establecimientosalud"
description: "Capa vectorial SaludEducacion:Establecimientos de Salud de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_saludeducacion_establecimientos_de_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_saludeducacion_establecimientos_de_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_establecimientos_de_salud/metadata.json"
    title: "Metadatos de SaludEducacion:Establecimientos de Salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_establecimientos_de_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "establecimientosalud"
    alt_label:
      - "SaludEducacion:Establecimientos de Salud"
      - "geodatosbolivia_umsa_iiag_saludeducacion_establecimientos_de_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_saludeducacion_establecimientos_de_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 203891
      sha256: "8764fabe1ac72cfe943dab32ee4f7668e7250f870f42ed96dc816844cf3b9fca"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_saludeducacion_establecimientos_de_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1372290
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_saludeducacion_establecimientos_de_salud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 129569
      sha256: "e94eef4a9b93a0c41c0a182f16d5a5716aeba587ab7f03aa2bd3ff72d058b6d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_establecimientos_de_salud/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_establecimientos_de_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_establecimientos_de_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.569824, -22.852826, -57.71275, -10.015206]
---

# establecimientosalud

Capa vectorial SaludEducacion:Establecimientos de Salud de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `SaludEducacion:Establecimientos de Salud`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_saludeducacion_establecimientos_de_salud`](https://archive.org/details/geodatosbolivia_umsa_iiag_saludeducacion_establecimientos_de_salud)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3241
- **Extensión WGS84:** `[-69.569824, -22.852826, -57.71275, -10.015206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_establecimientos_de_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_saludeducacion_establecimientos_de_salud) (`https://archive.org/details/geodatosbolivia_umsa_iiag_saludeducacion_establecimientos_de_salud`).
[^metadata]: Metadatos de SaludEducacion:Establecimientos de Salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_establecimientos_de_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/saludeducacion_establecimientos_de_salud/datapackage.json`).
