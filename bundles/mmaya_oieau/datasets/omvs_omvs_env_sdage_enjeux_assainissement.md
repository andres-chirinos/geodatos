---
type: "Dataset"
title: "OMVS_ENV_SDAGE_Enjeux_Assainissement"
description: "Capa vectorial omvs:OMVS_ENV_SDAGE_Enjeux_Assainissement de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_assainissement"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_assainissement)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_assainissement/metadata.json"
    title: "Metadatos de omvs:OMVS_ENV_SDAGE_Enjeux_Assainissement en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_assainissement/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_ENV_SDAGE_Enjeux_Assainissement"
    alt_label:
      - "omvs:OMVS_ENV_SDAGE_Enjeux_Assainissement"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_assainissement"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_assainissement/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11655
      sha256: "159eef9067269f98faa14eed4356bb7e38f6a52093f703ab2744a9a92051d451"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_assainissement/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22385
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_assainissement/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42147
      sha256: "178dd077beb142292a4a845ec4011f9d41c5e4c2b9db6534613a08159f4f9dae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_assainissement/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_assainissement/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_assainissement/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.53218, 9.985579, -8.241548, 16.971528]
---

# OMVS_ENV_SDAGE_Enjeux_Assainissement

Capa vectorial omvs:OMVS_ENV_SDAGE_Enjeux_Assainissement de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_ENV_SDAGE_Enjeux_Assainissement`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_assainissement`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_assainissement)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-16.53218, 9.985579, -8.241548, 16.971528]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_assainissement/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_assainissement) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_assainissement`).
[^metadata]: Metadatos de omvs:OMVS_ENV_SDAGE_Enjeux_Assainissement en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_assainissement/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_assainissement/datapackage.json`).
