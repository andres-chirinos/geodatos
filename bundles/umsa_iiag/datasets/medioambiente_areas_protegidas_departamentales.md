---
type: "Dataset"
title: "aps_departamentales"
description: "Capa vectorial MedioAmbiente:Areas Protegidas Departamentales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_departamentales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_departamentales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_departamentales/metadata.json"
    title: "Metadatos de MedioAmbiente:Areas Protegidas Departamentales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_departamentales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aps_departamentales"
    alt_label:
      - "MedioAmbiente:Areas Protegidas Departamentales"
      - "geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_departamentales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_departamentales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 107939
      sha256: "277bad934d397d8df09588a6f226af1807800bb3bdaab70b4ded127fff23a1ef"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_departamentales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 254911
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_departamentales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41855
      sha256: "7c9187ce8cdc95da4b344d19bf5616fc792bcc0a58e945112a854b1111394f19"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_departamentales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_departamentales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_departamentales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.536636, -21.898384, -58.959633, -9.667979]
---

# aps_departamentales

Capa vectorial MedioAmbiente:Areas Protegidas Departamentales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `MedioAmbiente:Areas Protegidas Departamentales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_departamentales`](https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_departamentales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-68.536636, -21.898384, -58.959633, -9.667979]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_departamentales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_departamentales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_departamentales`).
[^metadata]: Metadatos de MedioAmbiente:Areas Protegidas Departamentales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_departamentales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_departamentales/datapackage.json`).
