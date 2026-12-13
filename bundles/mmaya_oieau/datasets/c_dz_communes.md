---
type: "Dataset"
title: "DZ_AD_Communes"
description: "Capa vectorial c_dz:communes de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_communes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_dz_communes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_communes/metadata.json"
    title: "Metadatos de c_dz:communes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_communes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "DZ_AD_Communes"
    alt_label:
      - "c_dz:communes"
      - "geodatosbolivia_mmaya_oieau_c_dz_communes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_communes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5217102
      sha256: "40602c9889e57b24eaa32bc733780518d21521c5049ef3cfe103834949b74d72"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_communes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21612372
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_communes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2096748
      sha256: "fd81f42fb1b4563ae6c9bcd40d0485592533b30a5d59b9cbdb756e0d88a344d4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_communes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_communes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_communes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-8.683645, 18.954418, 11.998561, 37.087915]
---

# DZ_AD_Communes

Capa vectorial c_dz:communes de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_dz:communes`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_dz_communes`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_communes)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1562
- **Extensión WGS84:** `[-8.683645, 18.954418, 11.998561, 37.087915]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_communes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_dz_communes) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_communes`).
[^metadata]: Metadatos de c_dz:communes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_communes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_communes/datapackage.json`).
