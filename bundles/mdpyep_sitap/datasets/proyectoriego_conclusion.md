---
type: "Dataset"
title: "conclusion"
description: "Capa vectorial proyectoRiego:conclusion de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_proyectoriego_conclusion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_proyectoriego_conclusion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_conclusion/metadata.json"
    title: "Metadatos de proyectoRiego:conclusion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_conclusion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "conclusion"
    alt_label:
      - "proyectoRiego:conclusion"
      - "geodatosbolivia_mdpyep_sitap_proyectoriego_conclusion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_proyectoriego_conclusion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 121216
      sha256: "9c5d169c4599a0c610d2ea4454dc8429cd68a2720468647c2f42bd7fe2defe7a"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_proyectoriego_conclusion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 971866
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_proyectoriego_conclusion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 93379
      sha256: "efd6eec2072a5b31f9fbe24c2d9dc7ed2d77969fff4bcb64cb1f46b70c96e281"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_conclusion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_conclusion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_conclusion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.530126, -22.710014, -61.810269, -14.819744]
---

# conclusion

Capa vectorial proyectoRiego:conclusion de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `proyectoRiego:conclusion`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_proyectoriego_conclusion`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_proyectoriego_conclusion)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:404000`
- **Número de entidades:** 1769
- **Extensión WGS84:** `[-69.530126, -22.710014, -61.810269, -14.819744]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_conclusion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_proyectoriego_conclusion) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_proyectoriego_conclusion`).
[^metadata]: Metadatos de proyectoRiego:conclusion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_conclusion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_conclusion/datapackage.json`).
