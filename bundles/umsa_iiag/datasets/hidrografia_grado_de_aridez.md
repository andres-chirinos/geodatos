---
type: "Dataset"
title: "ucr_Grado_de_aridez"
description: "Capa vectorial Hidrografia:Grado de Aridez de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "umsa_iiag"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_grado_de_aridez"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_grado_de_aridez)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_grado_de_aridez/metadata.json"
    title: "Metadatos de Hidrografia:Grado de Aridez en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_grado_de_aridez/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ucr_Grado_de_aridez"
    alt_label:
      - "Hidrografia:Grado de Aridez"
      - "geodatosbolivia_umsa_iiag_hidrografia_grado_de_aridez"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_grado_de_aridez/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 418448
      sha256: "89d66b4f417462207616261e5b63b086e8fa882a0a451df96ddafe00418af379"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_grado_de_aridez/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1045973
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_grado_de_aridez/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_grado_de_aridez/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_grado_de_aridez/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.917969, -57.428363, -9.656503]
---

# ucr_Grado_de_aridez

Capa vectorial Hidrografia:Grado de Aridez de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Hidrografia:Grado de Aridez`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_hidrografia_grado_de_aridez`](https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_grado_de_aridez)[^archive]
- **Fecha de archivado:** `2026-11-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.651537, -22.917969, -57.428363, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_grado_de_aridez/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_grado_de_aridez) (`https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_grado_de_aridez`).
[^metadata]: Metadatos de Hidrografia:Grado de Aridez en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_grado_de_aridez/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_grado_de_aridez/datapackage.json`).
