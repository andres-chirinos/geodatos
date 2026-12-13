---
type: "Dataset"
title: "estaciones_pasivas"
description: "Capa vectorial geodesia:estaciones_pasivas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_geodesia_estaciones_pasivas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_geodesia_estaciones_pasivas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_pasivas/metadata.json"
    title: "Metadatos de geodesia:estaciones_pasivas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_pasivas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "estaciones_pasivas"
    alt_label:
      - "geodesia:estaciones_pasivas"
      - "geodatosbolivia_umsa_iiag_geodesia_estaciones_pasivas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_geodesia_estaciones_pasivas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14492
      sha256: "b83e559e61ea92e26ed6700313a1e22991a4dca50a00b198e7475bffe394a209"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_geodesia_estaciones_pasivas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49553
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_geodesia_estaciones_pasivas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32361
      sha256: "cdb9f52c2f07b3f1ab72b81d36224756d44c85a196db9f367f9576f4899c9f3b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_pasivas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_pasivas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_pasivas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.43557, -22.32286, -57.75522, -10.38847]
---

# estaciones_pasivas

Capa vectorial geodesia:estaciones_pasivas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geodesia:estaciones_pasivas`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_geodesia_estaciones_pasivas`](https://archive.org/details/geodatosbolivia_umsa_iiag_geodesia_estaciones_pasivas)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 124
- **Extensión WGS84:** `[-69.43557, -22.32286, -57.75522, -10.38847]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_pasivas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_geodesia_estaciones_pasivas) (`https://archive.org/details/geodatosbolivia_umsa_iiag_geodesia_estaciones_pasivas`).
[^metadata]: Metadatos de geodesia:estaciones_pasivas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_pasivas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_pasivas/datapackage.json`).
