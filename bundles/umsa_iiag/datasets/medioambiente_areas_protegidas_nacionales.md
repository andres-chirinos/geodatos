---
type: "Dataset"
title: "aps_nacionales"
description: "Capa vectorial MedioAmbiente:Areas Protegidas Nacionales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_nacionales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_nacionales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_nacionales/metadata.json"
    title: "Metadatos de MedioAmbiente:Areas Protegidas Nacionales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_nacionales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aps_nacionales"
    alt_label:
      - "MedioAmbiente:Areas Protegidas Nacionales"
      - "geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_nacionales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_nacionales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 507419
      sha256: "594027fa299bdb5a0c70333c0f5372c702596a95f41155bb1639a0c6d67705f8"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_nacionales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1232105
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_nacionales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106461
      sha256: "4f308cac35544b4fc703840ada10909e99a16f15c23f9dcd077e75b21fe71587"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_nacionales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_nacionales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_nacionales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.9007, -57.454202, -11.278329]
---

# aps_nacionales

Capa vectorial MedioAmbiente:Areas Protegidas Nacionales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `MedioAmbiente:Areas Protegidas Nacionales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_nacionales`](https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_nacionales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-69.361466, -22.9007, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_nacionales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_nacionales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_nacionales`).
[^metadata]: Metadatos de MedioAmbiente:Areas Protegidas Nacionales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_nacionales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_nacionales/datapackage.json`).
