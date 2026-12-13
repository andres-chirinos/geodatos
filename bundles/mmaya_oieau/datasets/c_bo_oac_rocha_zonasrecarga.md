---
type: "Dataset"
title: "OAC_ENV_ROCHA Zonas Recarga"
description: "Capa vectorial c_bo_oac:ROCHA_ZonasRecarga de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_zonasrecarga"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_zonasrecarga)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_zonasrecarga/metadata.json"
    title: "Metadatos de c_bo_oac:ROCHA_ZonasRecarga en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_zonasrecarga/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_ENV_ROCHA Zonas Recarga"
    alt_label:
      - "c_bo_oac:ROCHA_ZonasRecarga"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_zonasrecarga"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_zonasrecarga/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1201281
      sha256: "de4b8a64d9e7015fec26f6e4eabf6f0f46149475103e2625aec678f392728c4a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_zonasrecarga/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2995961
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_zonasrecarga/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 168589
      sha256: "c0ac22c13a505cde5ee439646b0637dc092098f991b605176694628c0012f894"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_zonasrecarga/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_zonasrecarga/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_zonasrecarga/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.40092, -17.692737, -65.706217, -17.304021]
---

# OAC_ENV_ROCHA Zonas Recarga

Capa vectorial c_bo_oac:ROCHA_ZonasRecarga de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:ROCHA_ZonasRecarga`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_zonasrecarga`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_zonasrecarga)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-66.40092, -17.692737, -65.706217, -17.304021]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_zonasrecarga/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_zonasrecarga) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_zonasrecarga`).
[^metadata]: Metadatos de c_bo_oac:ROCHA_ZonasRecarga en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_zonasrecarga/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_zonasrecarga/datapackage.json`).
