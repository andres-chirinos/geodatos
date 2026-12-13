---
type: "Dataset"
title: "OMVS_ENV_Zones_protegees"
description: "Capa vectorial omvs:OMVS_ENV_Zones_protegees de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_zones_protegees"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_zones_protegees)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_zones_protegees/metadata.json"
    title: "Metadatos de omvs:OMVS_ENV_Zones_protegees en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_zones_protegees/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_ENV_Zones_protegees"
    alt_label:
      - "omvs:OMVS_ENV_Zones_protegees"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_env_zones_protegees"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_zones_protegees/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8443
      sha256: "f88d6d23d0212b99114e63275bf797db70fa3f9f8a3a2143afe338d050a74f49"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_zones_protegees/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11448
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_zones_protegees/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22271
      sha256: "ba8031585693c08b2c7f8b3d1455913ae148aeabb0670e9bfd433bf6e9f108d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_zones_protegees/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_zones_protegees/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_zones_protegees/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.758297, 11.332102, -8.340216, 16.833059]
---

# OMVS_ENV_Zones_protegees

Capa vectorial omvs:OMVS_ENV_Zones_protegees de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_ENV_Zones_protegees`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_env_zones_protegees`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_zones_protegees)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-16.758297, 11.332102, -8.340216, 16.833059]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_zones_protegees/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_zones_protegees) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_zones_protegees`).
[^metadata]: Metadatos de omvs:OMVS_ENV_Zones_protegees en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_zones_protegees/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_zones_protegees/datapackage.json`).
