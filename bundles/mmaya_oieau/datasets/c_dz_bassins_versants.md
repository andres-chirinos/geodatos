---
type: "Dataset"
title: "DZ_SW_Bassins versants en Algérie"
description: "Capa vectorial c_dz:bassins_versants de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_bassins_versants"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_dz_bassins_versants)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_bassins_versants/metadata.json"
    title: "Metadatos de c_dz:bassins_versants en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_bassins_versants/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "DZ_SW_Bassins versants en Algérie"
    alt_label:
      - "c_dz:bassins_versants"
      - "geodatosbolivia_mmaya_oieau_c_dz_bassins_versants"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_bassins_versants/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 623928
      sha256: "7806e4fcabf09089a905d3151b042281952b0e7c4ce900810241139b0fc27f86"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_bassins_versants/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1360259
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_bassins_versants/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 111620
      sha256: "fb547c82ac49fe3c0d7e451cc6ec51cddf78af44e691552a6f01109ce87e5433"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_bassins_versants/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_bassins_versants/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_bassins_versants/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-2.263827, 32.732735, 8.696722, 37.088356]
---

# DZ_SW_Bassins versants en Algérie

Capa vectorial c_dz:bassins_versants de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_dz:bassins_versants`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_dz_bassins_versants`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_bassins_versants)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-2.263827, 32.732735, 8.696722, 37.088356]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_bassins_versants/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_dz_bassins_versants) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_bassins_versants`).
[^metadata]: Metadatos de c_dz:bassins_versants en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_bassins_versants/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_bassins_versants/datapackage.json`).
