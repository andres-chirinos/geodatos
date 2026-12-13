---
type: "Dataset"
title: "UH_NIVEL5_NOMBRES"
description: "Capa vectorial Hidrografia:Mapa de Cuencas Nivel 5 de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_mapa_de_cuencas_nivel_5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_mapa_de_cuencas_nivel_5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_mapa_de_cuencas_nivel_5/metadata.json"
    title: "Metadatos de Hidrografia:Mapa de Cuencas Nivel 5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_mapa_de_cuencas_nivel_5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "UH_NIVEL5_NOMBRES"
    alt_label:
      - "Hidrografia:Mapa de Cuencas Nivel 5"
      - "geodatosbolivia_umsa_iiag_hidrografia_mapa_de_cuencas_nivel_5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_mapa_de_cuencas_nivel_5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60305111
      sha256: "ea2374ac0e227906441e5eac36b1fe363b99c09b876f7a85ef993b9bc8cffe80"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_mapa_de_cuencas_nivel_5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 202623123
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_mapa_de_cuencas_nivel_5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 9037764
      sha256: "aec4b89b3a6e7e4ac8558c3d5cfccfcf16f27b0803a658a6fd0cc6e28c44d657"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_mapa_de_cuencas_nivel_5/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_mapa_de_cuencas_nivel_5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_mapa_de_cuencas_nivel_5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# UH_NIVEL5_NOMBRES

Capa vectorial Hidrografia:Mapa de Cuencas Nivel 5 de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Hidrografia:Mapa de Cuencas Nivel 5`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_hidrografia_mapa_de_cuencas_nivel_5`](https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_mapa_de_cuencas_nivel_5)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1996
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_mapa_de_cuencas_nivel_5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_mapa_de_cuencas_nivel_5) (`https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_mapa_de_cuencas_nivel_5`).
[^metadata]: Metadatos de Hidrografia:Mapa de Cuencas Nivel 5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_mapa_de_cuencas_nivel_5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_mapa_de_cuencas_nivel_5/datapackage.json`).
