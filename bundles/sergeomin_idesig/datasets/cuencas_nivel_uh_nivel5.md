---
type: "Dataset"
title: "UH_NIVEL5"
description: "Capa vectorial cuencas_nivel:UH_NIVEL5 de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel5/metadata.json"
    title: "Metadatos de cuencas_nivel:UH_NIVEL5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "UH_NIVEL5"
    alt_label:
      - "cuencas_nivel:UH_NIVEL5"
      - "geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60305006
      sha256: "5be156496ffea24e409ee4a5d9aa1fc93ce1a3c62b3eb392779fc3f0c523366c"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 202595179
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/sergeomin_idesig.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel5/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# UH_NIVEL5

Capa vectorial cuencas_nivel:UH_NIVEL5 de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cuencas_nivel:UH_NIVEL5`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel5`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel5)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1996
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel5) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel5`).
[^metadata]: Metadatos de cuencas_nivel:UH_NIVEL5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel5/datapackage.json`).
